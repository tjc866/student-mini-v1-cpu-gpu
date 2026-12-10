#!/usr/bin/env python3
"""把固件切到“软件/硬件同时算并比对”的调试模式，用来定位 RQ8 的分歧。

背景：RQ8 走硬件时 P3 结果与软件不一致，但不是错误码（状态 0），
说明硬件静默给出了不同的数值（或读回时序有问题）。
静态分析没能定位，只能在实际运行里抓第一处不一致的输入。

调试模式下每个调用会：
  1. 同时算硬件与软件；
  2. 若结果不同，把输入（value / scale 位模式 / 两者结果）打印一行；
  3. 返回软件结果，保证后续数据仍然正确。

用法：
    python3 cpu/tools/patch_rq8_debug.py            # 切到调试模式
    python3 cpu/tools/patch_rq8_debug.py --revert   # 恢复交付版本
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "sources" / "software" / "student_mini_scalar.c"
HDR = ROOT / "sources" / "software" / "include" / "w8a8_mmio_promotion.h"

SLOT_START = "#ifdef COURSE_W8A8_MMIO"
SLOT_END = "#endif"

DELIVER = """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#define course_int32_scale_to_q5_11 course_promotion_int32_scale_to_q5_11
/* RQ8 暂走软件：硬件在 P3 上与软件不一致，待定位 */
#endif
"""

DEBUG = """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#include <stdio.h>

/* 调试用：两个都算，比较后返回软件结果，并打印第一处不一致 */
static unsigned long dbg_f2b(float s) {
    union { float f; unsigned u; } b; b.f = s; return (unsigned long)b.u;
}

static int dbg_q511(int32_t value, float scale, int16_t *result) {
    int16_t hw = 0, sw = 0;
    int hst = course_w8a8_int32_scale_to_q5_11(value, scale, &hw);
    (void)course_int32_scale_to_q5_11(value, scale, &sw);
    if (hst == 0 && hw != sw) {
        static int shown = 0;
        if (shown++ < 8)
            printf("DBG Q511 value=%ld scale=0x%08lx hw=%d sw=%d\\n",
                   (long)value, (unsigned long)dbg_f2b(scale), (int)hw, (int)sw);
    }
    return course_int32_scale_to_q5_11(value, scale, result);
}

static int dbg_rq8(int64_t value, float scale, int8_t *result) {
    int8_t hw = 0, sw = 0;
    int hst = course_w8a8_q22_requantize_int8(value, scale, &hw);
    (void)course_q22_requantize_int8(value, scale, &sw);
    if (hst == 0 && hw != sw) {
        static int shown = 0;
        if (shown++ < 8)
            printf("DBG RQ8 value=%ld,%ld scale=0x%08lx hw=%d sw=%d\\n",
                   (long)(value >> 32), (long)(uint32_t)value,
                   (unsigned long)dbg_f2b(scale), (int)hw, (int)sw);
    }
    return course_q22_requantize_int8(value, scale, result);
}

#define course_int32_scale_to_q5_11 dbg_q511
#define course_q22_requantize_int8 dbg_rq8
#endif
"""


def replace_slot(text, block):
    start = text.find(SLOT_START)
    if start < 0:
        raise SystemExit("找不到 COURSE_W8A8_MMIO 块，先跑 apply_w8a8.py")
    end = text.find(SLOT_END, start)
    end = text.index("\n", end) + 1
    return text[:start] + block + text[end:]


def main():
    revert = "--revert" in sys.argv
    block = DELIVER if revert else DEBUG
    # 两条路径都改：源文件里的宏块 + 头文件里的包装（调试模式不直接用包装）
    text = SRC.read_text(encoding="utf-8")
    SRC.write_text(replace_slot(text, block), encoding="utf-8")
    print("已切到", "交付版本" if revert else "调试比对模式")
    print("头文件:", HDR)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
