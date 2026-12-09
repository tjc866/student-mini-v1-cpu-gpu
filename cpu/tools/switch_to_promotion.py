#!/usr/bin/env python3
"""把固件绑定从“直连硬件”改成“硬件优先 + 失败回退软件”。

原绑定：
    #define course_int32_scale_to_q5_11 course_w8a8_int32_scale_to_q5_11
问题是硬件对非法缩放返回 -2 时不写结果，而调用方忽略返回值，于是
输出参数保留了上一次的旧值（表现为“错位”或“全 0”）。

新绑定用头文件里的 course_promotion_*：先试硬件，失败立刻用软件重算，
结果与纯软件实现完全一致，同时常见路径仍然走硬件。
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "sources" / "software" / "student_mini_scalar.c"

BLOCK = """#ifdef COURSE_W8A8_MMIO
#include "include/w8a8_mmio_promotion.h"
#define course_int32_scale_to_q5_11 course_promotion_int32_scale_to_q5_11
#define course_q22_requantize_int8 course_promotion_q22_requantize_int8
#endif
"""


def main():
    text = SRC.read_text(encoding="utf-8")
    start = text.find("#ifdef COURSE_W8A8_MMIO")
    end = text.find("#endif", start)
    if start < 0 or end < 0:
        print("找不到 COURSE_W8A8_MMIO 块")
        return 1
    end += len("#endif\n")
    new = text[:start] + BLOCK + text[end:]
    if "--check" in sys.argv:
        print(new[start:start + len(BLOCK)])
        return 0
    SRC.write_text(new, encoding="utf-8")
    print("已改为“硬件优先 + 软件回退”绑定")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
