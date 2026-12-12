#!/usr/bin/env python3
"""生成 vortex_sp_32x1024_w4 的 LEF（宏抽象视图）。

尺寸来源：physical/cpu/top/config/macro-placement.tcl 的宏坐标反推，并用 die 尺寸交叉验证
    x: 185.37 → 1029.93，间距 844.56 = 754.56(宽) + 90(通道)
    6 个并排：185.37 + 6*844.56 - 90 = 5162.7 ≈ die 宽 5200 ✓
    y: 第 1 行 469.76，第 2 行 3519.56；ROM 簇在 1871..3341 之间
    → 高度 ≈ 1080（1024 行 × 1.055 µm 行距）

引脚布局参照 ROM 宏的模板：底边 met2 上摆一排，电源在 met4 条带，整块 OBS。
注意：这是"可布线"的合理抽象，不是从 OpenRAM 原始 LEF 抽取的精确引脚位置。
"""
from pathlib import Path

NAME = "vortex_sp_32x1024_w4"
WIDTH = 754.56
HEIGHT = 1080.0

# (pin base name, direction, width)  —— 顺序决定底边摆放次序
PINS = [
    ("csb0", "INPUT", 1),
    ("csb1", "INPUT", 1),
    ("clk0", "INPUT", 1),
    ("clk1", "INPUT", 1),
    ("addr0", "INPUT", 10),
    ("addr1", "INPUT", 10),
    ("din0", "INPUT", 32),
    ("wmask0", "INPUT", 4),
    ("dout1", "OUTPUT", 32),
]

PIN_W = 0.14      # 引脚宽（与 ROM 模板一致）
PIN_H = 0.485     # 伸出高度
MARGIN = 12.0     # 两侧留白


def bit_names(base, width):
    if width == 1:
        return [base]
    return [f"{base}[{i}]" for i in range(width)]


def main():
    all_pins = []
    for base, direction, width in PINS:
        for b in bit_names(base, width):
            all_pins.append((b, direction))

    total = len(all_pins)
    usable = WIDTH - 2 * MARGIN
    pitch = usable / total

    out = []
    out.append("VERSION 5.8 ;")
    out.append('BUSBITCHARS "[]" ;')
    out.append('DIVIDERCHAR "/" ;')
    out.append("UNITS")
    out.append("    DATABASE MICRONS 1000 ;")
    out.append("END UNITS")
    out.append("")
    out.append(f"MACRO {NAME}")
    out.append(f"  FOREIGN {NAME} 0 0 ;")
    out.append("  CLASS BLOCK ;")
    out.append(f"  SIZE {WIDTH:.2f} BY {HEIGHT:.2f} ;")

    for idx, (pin, direction) in enumerate(all_pins):
        x = MARGIN + idx * pitch + (pitch - PIN_W) / 2.0
        out.append(f"  PIN {pin}")
        out.append(f"    DIRECTION {direction} ;")
        out.append("    USE SIGNAL ;")
        out.append("    PORT")
        out.append("      LAYER met2 ;")
        out.append(f"        RECT  {x:.3f} 0 {x + PIN_W:.3f} {PIN_H:.3f} ;")
        out.append("    END")
        out.append(f"  END {pin}")

    # 电源条带（met4），照 ROM 模板的比例
    n_strap = 10
    strap_w = 1.6
    for name, use, offset in (("VDD", "POWER", 0.38), ("VSS", "GROUND", 1.0)):
        out.append(f"  PIN {name}")
        out.append("    DIRECTION INOUT ;")
        out.append(f"    USE {use} ;")
        out.append("    PORT")
        out.append("      LAYER met4 ;")
        inner = WIDTH - 2 * MARGIN
        for k in range(n_strap):
            cx = MARGIN + inner * (k + offset) / n_strap
            out.append(f"        RECT  {cx - strap_w/2:.2f} 10.64 {cx + strap_w/2:.2f} {HEIGHT - 11.44:.2f} ;")
        out.append("    END")
        out.append(f"  END {name}")

    out.append("  OBS")
    for layer in ("nwell", "pwell", "li1", "met1", "met2", "met3", "met4"):
        out.append(f"    LAYER {layer} ;")
        out.append(f"     RECT  {MARGIN * 0.84:.2f} 0 {WIDTH - MARGIN * 0.84:.2f} {HEIGHT - 11.44:.2f} ;")
    out.append("  END")
    out.append(f"END {NAME}")
    out.append("END LIBRARY")

    dst = Path(__file__).resolve().parent / "models" / f"{NAME}.lef"
    dst.write_text("\n".join(out) + "\n")
    print(f"写出 {dst}：{total} 个信号引脚，尺寸 {WIDTH}×{HEIGHT} µm")


if __name__ == "__main__":
    main()
