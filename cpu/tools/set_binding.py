#!/usr/bin/env python3
"""设置固件绑定。

  delivery  Q511 走硬件 + 回退，RQ8 走软件（交付版本）
  both      两个都走硬件 + 回退（实验用）
  off       全软件（等价基线）
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "sources" / "software" / "student_mini_scalar.c"

BLOCKS = {
    "delivery": """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#define course_int32_scale_to_q5_11 course_promotion_int32_scale_to_q5_11
/* RQ8 仍走软件：硬件路径的数值一致性待单独验证（见报告 4.5） */
#endif
""",
    "both": """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#define course_int32_scale_to_q5_11 course_promotion_int32_scale_to_q5_11
#define course_q22_requantize_int8 course_promotion_q22_requantize_int8
#endif
""",
    "off": """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#endif
""",
}


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "delivery"
    if mode not in BLOCKS:
        raise SystemExit("用法: set_binding.py [delivery|both|off]")
    text = SRC.read_text(encoding="utf-8")
    start = text.find("#ifdef COURSE_W8A8_MMIO")
    if start < 0:
        raise SystemExit("找不到 COURSE_W8A8_MMIO 块")
    end = text.find("#endif", start)
    end = text.index("\n", end) + 1
    SRC.write_text(text[:start] + BLOCKS[mode] + text[end:], encoding="utf-8")
    print("绑定已设为:", mode)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
