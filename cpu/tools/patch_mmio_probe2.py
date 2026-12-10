#!/usr/bin/env python3
"""第二个探针：给每个寄存器写不同的特征值再读回，暴露地址映射错位。

上一个探针显示 op/lo 写不进去、scale 能进去。可能是：
  a) 只有最后一次写生效（写缓冲/合并）
  b) 地址译码错位（几个偏移落到同一个寄存器）
  c) 部分寄存器根本没被写

用互不相同的特征值 0xA1/0xB2/0xC3/0xD4/0xE5 一次就能区分。
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "sources" / "software" / "student_mini_scalar.c"

BLOCK = """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#include <stdio.h>

static int probe_budget = 1;

static int probe_q511(int32_t value, float scale, int16_t *result) {
    if (probe_budget > 0) {
        probe_budget--;

        COURSE_W8A8_WRITE(COURSE_W8A8_OP,       0xA1u);
        unsigned r_op = COURSE_W8A8_READ(COURSE_W8A8_OP);
        COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_LO, 0xB2u);
        unsigned r_lo = COURSE_W8A8_READ(COURSE_W8A8_VALUE_LO);
        COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_HI, 0xC3u);
        unsigned r_hi = COURSE_W8A8_READ(COURSE_W8A8_VALUE_HI);
        COURSE_W8A8_WRITE(COURSE_W8A8_SCALE,    0xD4u);
        unsigned r_sc = COURSE_W8A8_READ(COURSE_W8A8_SCALE);

        printf("PROBE2 expect a1 b2 c3 d4 | got op=%02x lo=%02x hi=%02x sc=%02x\\n",
               r_op & 0xFFu, r_lo & 0xFFu, r_hi & 0xFFu, r_sc & 0xFFu);

        // 再试：连续写同一个寄存器三遍，看是不是"只有最后一次生效"
        COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_LO, 0x11u);
        COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_LO, 0x22u);
        COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_LO, 0x33u);
        unsigned r_lo2 = COURSE_W8A8_READ(COURSE_W8A8_VALUE_LO);
        printf("PROBE2 seq 11/22/33 -> lo=%02x\\n", r_lo2 & 0xFFu);
    }
    return course_int32_scale_to_q5_11(value, scale, result);
}

#define course_int32_scale_to_q5_11 probe_q511
#endif
"""


def main():
    text = SRC.read_text(encoding="utf-8")
    start = text.find("#ifdef COURSE_W8A8_MMIO")
    if start < 0:
        raise SystemExit("找不到 COURSE_W8A8_MMIO 块")
    end = text.find("#endif", start)
    end = text.index("\n", end) + 1
    SRC.write_text(text[:start] + BLOCK + text[end:], encoding="utf-8")
    print("已切到探针 2（特征值 + 连写）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
