/* Firmware side of the CPU chain: the two requantization helpers, bound to the
 * w8a8 window, with a software fallback when the hardware refuses.
 *
 * The call sites do not change -- only the symbol they link to.  This mirrors
 * the reference design ("link-time binding of the two helpers").
 *
 * Two builds are supported from the same file:
 *   - target:   COURSE_W8A8_BASE (default 0x4000_0000) is memory-mapped
 *   - host test: define COURSE_W8A8_MOCK and provide the two mock accessors
 *
 * NOTE: include this AFTER operator_scalar.h.  Do not include
 * platform_numeric_runtime.h in the same unit without the COURSE_PROMOTION_*
 * guards, or the scalar fallback below would expand to itself.
 */
#ifndef COURSE_W8A8_MMIO_PROMOTION_H
#define COURSE_W8A8_MMIO_PROMOTION_H

#include <stdint.h>

#include "include/operator_scalar.h"

#ifndef COURSE_W8A8_BASE
#define COURSE_W8A8_BASE 0xE1000000u
#endif

#ifdef COURSE_W8A8_MOCK
uint32_t course_w8a8_mock_read(uint32_t offset);
void     course_w8a8_mock_write(uint32_t offset, uint32_t value);
#define COURSE_W8A8_WRITE(off, val) course_w8a8_mock_write((off), (val))
#define COURSE_W8A8_READ(off)       course_w8a8_mock_read(off)
#else
#define COURSE_W8A8_WRITE(off, val) \
    (*(volatile uint32_t *)(COURSE_W8A8_BASE + (uint32_t)(off)) = (uint32_t)(val))
#define COURSE_W8A8_READ(off) \
    (*(volatile uint32_t *)(COURSE_W8A8_BASE + (uint32_t)(off)))
#endif

/* Register map, see README section 6. */
#define COURSE_W8A8_OP      0x00u
#define COURSE_W8A8_VALUE_LO 0x04u
#define COURSE_W8A8_VALUE_HI 0x08u
#define COURSE_W8A8_SCALE   0x0Cu
#define COURSE_W8A8_GO      0x10u
#define COURSE_W8A8_RESULT  0x14u
#define COURSE_W8A8_STATUS  0x18u

static inline uint32_t course_w8a8_f2b(float value) {
    union { float f; uint32_t u; } bits;
    bits.f = value;
    return bits.u;
}

static inline float course_w8a8_b2f(uint32_t bits) {
    union { float f; uint32_t u; } value;
    value.u = bits;
    return value.f;
}

/* OP 寄存器是共用的，两个函数必须共享同一份缓存状态，否则会互相踩。
 * 早期版本各自持有 static，导致 Q511 误走 RQ8 路径。 */
static int course_w8a8_current_op = -1;

/* Returns 0 on success, -2 on a refused scale, -3 on a value that does not fit.
 *
 * 每次调用只做三次总线访问：写 LO、写 SCALE、读 RESULT。
 * - OP 只在切换时写一次（P1/P2 固定用 Q5.11，整个算子只写一次）
 * - 不再写 GO、不再读 STATUS：状态以哨兵值编码在 RESULT 里
 * 早期版本每次调用要 6 次访问，加上总线的一拍等待，把 P1/P2 拖慢到负收益。 */
static inline int course_w8a8_int32_scale_to_q5_11(int32_t value, float scale, int16_t *result) {
    uint32_t bits;
    if (!result) return -1;
    bits = course_w8a8_f2b(scale);
    if (course_w8a8_current_op != 0) {
        COURSE_W8A8_WRITE(COURSE_W8A8_OP, 0u);
        course_w8a8_current_op = 0;
    }
    COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_LO, (uint32_t)value);
    COURSE_W8A8_WRITE(COURSE_W8A8_SCALE, bits);
    {
        uint32_t r = COURSE_W8A8_READ(COURSE_W8A8_RESULT);
        if (r == 0x80000000u) return -2;
        if (r == 0x80000001u) return -3;
        *result = (int16_t)r;
    }
    return 0;
}

static inline int course_w8a8_q22_requantize_int8(int64_t value_q22, float scale, int8_t *result) {
    uint32_t bits;
    if (!result) return -1;
    if (value_q22 < -INT64_C(140737488355328) || value_q22 > INT64_C(140737488355327)) return -3;
    bits = course_w8a8_f2b(scale);
    if (course_w8a8_current_op != 1) {
        COURSE_W8A8_WRITE(COURSE_W8A8_OP, 1u);
        course_w8a8_current_op = 1;
    }
    COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_LO, (uint32_t)((uint64_t)value_q22 & 0xFFFFFFFFu));
    COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_HI, (uint32_t)((uint64_t)value_q22 >> 32));
    COURSE_W8A8_WRITE(COURSE_W8A8_SCALE, bits);
    {
        uint32_t r = COURSE_W8A8_READ(COURSE_W8A8_RESULT);
        if (r == 0x80000000u) return -2;
        if (r == 0x80000001u) return -3;
        *result = (int8_t)r;
    }
    return 0;
}

/* Drop-in replacements: try the hardware, fall back to the scalar reference.
 * The fallback must exist -- the contract says an illegal scale has to behave
 * exactly like the software function, not like "whatever the unit did".
 *
 * 注：曾在软件里加过一次“先判缩放合法性再决定走不走硬件”的预检，
 * 实测反而更慢（P1 从 +2.6% 掉到 −0.6%，106 题回退超过 5%）：每题要调用上百次，
 * 6 条指令的判定成本超过了省下的那趟总线。这里保留不带预检的版本。 */
static inline int course_promotion_int32_scale_to_q5_11(int32_t value, float scale, int16_t *result) {
    if (course_w8a8_int32_scale_to_q5_11(value, scale, result) == 0) return 0;
    return course_int32_scale_to_q5_11(value, scale, result);
}

static inline int course_promotion_q22_requantize_int8(int64_t value_q22, float scale, int8_t *result) {
    if (course_w8a8_q22_requantize_int8(value_q22, scale, result) == 0) return 0;
    return course_q22_requantize_int8(value_q22, scale, result);
}

#endif /* COURSE_W8A8_MMIO_PROMOTION_H */
