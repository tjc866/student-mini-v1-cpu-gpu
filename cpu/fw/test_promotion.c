/* Host test for the firmware binding (no RISC-V toolchain needed).
 *
 * It replaces the memory-mapped window with a mock that behaves like the RTL
 * (same register map, same status codes) and then:
 *
 *   1. runs all 4741 golden vectors through the promoted helpers and compares
 *      them with the frozen scalar functions;
 *   2. forces the mock to refuse every request, and checks that the fallback
 *      still produces the scalar answer -- that is the "illegal scale must
 *      behave like software" requirement.
 *
 * Build (see run.sh fw):
 *   gcc -O2 -DCOURSE_W8A8_MOCK -I <sources/software> -I <sources/software>/include \
 *       test_promotion.c <sources/software>/operator_scalar.c -o test_promotion
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#include "include/operator_scalar.h"

#define COURSE_W8A8_MOCK 1
#include "w8a8_mmio_promotion.h"

/* ------------------------------------------------------------------ mock */
static uint32_t regs[8];
static int mock_refuse = 0;      /* test hook: make the unit answer status 1 */
static uint32_t mock_requests = 0;

static float bits_to_float(uint32_t bits) {
    float value;
    memcpy(&value, &bits, sizeof value);
    return value;
}

/* 与硬件同语义：读 RESULT 时才算，状态以哨兵编码在返回值里。
 * 早期版本是在写 GO 时算，固件改成一读即算之后 mock 也要跟着改。 */
uint32_t course_w8a8_mock_read(uint32_t offset) {
    if (offset == COURSE_W8A8_RESULT) {
        mock_requests++;
        int status;
        if (regs[COURSE_W8A8_OP >> 2] & 1u) {
            int64_t operand = (int64_t)(((uint64_t)regs[COURSE_W8A8_VALUE_HI >> 2] << 32)
                                        | regs[COURSE_W8A8_VALUE_LO >> 2]);
            int8_t result = 0;
            status = course_q22_requantize_int8(operand,
                         bits_to_float(regs[COURSE_W8A8_SCALE >> 2]), &result);
            if (status == 0 && mock_refuse) status = -2;
            if (status == -2) return 0x80000000u;
            if (status != 0)  return 0x80000001u;
            return (uint32_t)(int32_t)result;
        } else {
            int16_t result = 0;
            status = course_int32_scale_to_q5_11((int32_t)regs[COURSE_W8A8_VALUE_LO >> 2],
                         bits_to_float(regs[COURSE_W8A8_SCALE >> 2]), &result);
            if (status == 0 && mock_refuse) status = -2;
            if (status == -2) return 0x80000000u;
            if (status != 0)  return 0x80000001u;
            return (uint32_t)(int32_t)result;
        }
    }
    return regs[(offset >> 2) & 7u];
}

void course_w8a8_mock_write(uint32_t offset, uint32_t value) {
    regs[(offset >> 2) & 7u] = value;
}

/* -------------------------------------------------------------- the test */
int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s <w8a8_vectors.txt>\n", argv[0]);
        return 2;
    }
    FILE *in = fopen(argv[1], "r");
    if (!in) {
        fprintf(stderr, "cannot open %s\n", argv[1]);
        return 2;
    }

    unsigned long rows = 0, checked = 0, mismatches = 0;
    char line[256];
    while (fgets(line, sizeof line, in)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        int op, want_status;
        unsigned long long value;
        unsigned scale, want_result;
        if (sscanf(line, "%d %llx %x %d %x", &op, &value, &scale, &want_status, &want_result) != 5)
            continue;
        rows++;

        int status;
        long got;
        unsigned width;
        if (op == 0) {
            int16_t result = 0;
            status = course_promotion_int32_scale_to_q5_11((int32_t)(uint32_t)value,
                                                           bits_to_float(scale), &result);
            got = result;
            width = 0xFFFF;
        } else {
            int8_t result = 0;
            status = course_promotion_q22_requantize_int8((int64_t)value,
                                                          bits_to_float(scale), &result);
            got = result;
            width = 0xFF;
        }
        checked++;
        unsigned got_bits = (unsigned)got & width;
        unsigned want_bits = want_result & width;
        if (status != want_status || (status == 0 && got_bits != want_bits)) {
            if (mismatches < 20)
                fprintf(stderr, "MISMATCH op=%d value=0x%016llx scale=0x%08x: promoted(status %d, %ld) want(status %d, %u)\n",
                        op, value, scale, status, got, want_status, want_bits);
            mismatches++;
        }
    }
    fclose(in);
    printf("vectors: %lu rows, %lu checked, %lu mismatches\n", rows, checked, mismatches);
    if (mismatches) return 1;

    /* Exercise the fallback: refuse everything and confirm we still match. */
    mock_refuse = 1;
    unsigned fallback_checked = 0, fallback_bad = 0;
    int16_t q = 0;
    int8_t i8 = 0;
    int16_t q_ref = 0;
    int8_t i8_ref = 0;

    if (course_promotion_int32_scale_to_q5_11(12345, 0x1p-5f, &q) != 0 ||
        course_int32_scale_to_q5_11(12345, 0x1p-5f, &q_ref) != 0 || q != q_ref) {
        fallback_bad++;
    }
    fallback_checked++;
    if (course_promotion_q22_requantize_int8(INT64_C(1) << 41, 0.125f, &i8) != 0 ||
        course_q22_requantize_int8(INT64_C(1) << 41, 0.125f, &i8_ref) != 0 || i8 != i8_ref) {
        fallback_bad++;
    }
    fallback_checked++;
    printf("fallback: %u checked, %u bad (mock refused %u requests in total)\n",
           fallback_checked, fallback_bad, mock_requests);
    if (fallback_bad) {
        printf("FAIL - fallback does not reproduce the scalar result\n");
        return 1;
    }

    printf("PASS - firmware binding matches the golden vectors and falls back correctly\n");
    return 0;
}
