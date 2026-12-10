#!/usr/bin/env python3
"""MMIO 寄存器级探针：写进去再读回来，打印每个寄存器的实际值。

目的：定位"硬件输出是常量"是写不进还是读不出。
  - 读回值与写入值不同   -> 写路径问题（地址译码 / ack / 写使能）
  - 读回值相同但结果错   -> 计算或结果读取问题

每道题只在前 5 次调用时打印，避免刷屏。返回软件结果，保证后续数据仍然正确。

用法：
    python3 cpu/tools/patch_mmio_probe.py            # 切到探针模式
    python3 cpu/tools/patch_mmio_probe.py --revert   # 恢复交付版本
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "sources" / "software" / "student_mini_scalar.c"

DELIVER = """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#define course_int32_scale_to_q5_11 course_promotion_int32_scale_to_q5_11
/* RQ8 暂走软件：硬件在 P3 上与软件不一致，待定位 */
#endif
"""

PROBE = """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#include <stdio.h>

static int probe_budget = 5;

static int probe_q511(int32_t value, float scale, int16_t *result) {
    if (probe_budget > 0) {
        probe_budget--;
        union { float f; unsigned u; } sb;
        sb.f = scale;

        COURSE_W8A8_WRITE(COURSE_W8A8_OP,       0u);
        COURSE_W8A8_WRITE(COURSE_W8A8_VALUE_LO, (unsigned)value);
        COURSE_W8A8_WRITE(COURSE_W8A8_SCALE,    sb.u);

        unsigned rb_op = COURSE_W8A8_READ(COURSE_W8A8_OP);
        unsigned rb_lo = COURSE_W8A8_READ(COURSE_W8A8_VALUE_LO);
        unsigned rb_sc = COURSE_W8A8_READ(COURSE_W8A8_SCALE);

        COURSE_W8A8_WRITE(COURSE_W8A8_GO, 1u);

        unsigned rb_st = COURSE_W8A8_READ(COURSE_W8A8_STATUS);
        unsigned rb_rs = COURSE_W8A8_READ(COURSE_W8A8_RESULT);

        printf("PROBE v=%ld sc=0x%08x | wrote op=0 lo=0x%08x sc=0x%08x"
               " | read op=0x%08x lo=0x%08x sc=0x%08x st=%u rs=0x%08x\\n",
               (long)value, sb.u, (unsigned)value, sb.u,
               rb_op, rb_lo, rb_sc, rb_st, rb_rs);
    }
    return course_int32_scale_to_q5_11(value, scale, result);
}

#define course_int32_scale_to_q5_11 probe_q511
#endif
"""


def replace_block(text, block):
    start = text.find("#ifdef COURSE_W8A8_MMIO")
    if start < 0:
        raise SystemExit("找不到 COURSE_W8A8_MMIO 块，先跑 apply_w8a8.py")
    end = text.find("#endif", start)
    end = text.index("\n", end) + 1
    return text[:start] + block + text[end:]


def main():
    revert = "--revert" in sys.argv
    src = SRC.read_text(encoding="utf-8")
    SRC.write_text(replace_block(src, DELIVER if revert else PROBE), encoding="utf-8")
    print("已切到", "交付版本" if revert else "寄存器探针模式")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
