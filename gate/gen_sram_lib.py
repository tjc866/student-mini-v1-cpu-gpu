#!/usr/bin/env python3
"""生成 vortex_sp_32x1024_w4 的 Liberty 模型。

**这是近似模型，不是 OpenRAM 的表征结果。**
取值依据：同族 ROM bank 宏的 Roman 表征量级（setup ~3 ns、hold ~-1.2 ns、
读延迟 ~1.2 ns、引脚电容 2~6 fF），按 SRAM 容量（32 Kbit，约为 ROM 的 2 倍）略放大。
用途：让 OpenSTA / OpenROAD 能读到一个语法完整、量级合理的宏时序，
以便跑通整芯片综合与布线。报告里必须标明"SRAM 宏时序为近似值，非表征"。
"""
from pathlib import Path

NAME = "vortex_sp_32x1024_w4"
WIDTH = 754.56
HEIGHT = 1080.0
AREA = WIDTH * HEIGHT

CAP_IN = 0.0040      # 输入引脚电容 (pF)
CAP_CLK = 0.0320     # 时钟引脚电容
CAP_OUT = 0.0025     # 输出引脚电容
SETUP = 3.20000      # ns
HOLD = -1.20000      # ns
READ_RISE = 1.45000  # ns
READ_FALL = 1.38000
CELL_RISE_SLEW = 0.02800
CELL_FALL_SLEW = 0.03200
CLK_RISE = 0.34000
CLK_FALL = 0.35000

INPUTS = [("addr0", 10), ("addr1", 10), ("din0", 32), ("wmask0", 4)]
CLOCKS = ["clk0", "clk1"]
SELECTS = ["csb0", "csb1"]
OUTPUTS = [("dout1", 32)]


def names(base, width):
    return [base] if width == 1 else [f"{base}[{i}]" for i in range(width)]


def scalar_block(kind, value):
    return [
        f"        {kind}(scalar) {{",
        f'          values("{value:.5f}");',
        "        }",
    ]


def main():
    o = []
    o.append(f"library ({NAME}) {{")
    o.append('  comment                        : "approximate model, not characterized";')
    o.append("  delay_model                    : table_lookup;")
    o.append("  simulation                     : false;")
    o.append("  capacitive_load_unit (1,pF);")
    o.append("  leakage_power_unit             : 1pW;")
    o.append('  current_unit                   : "1mA";')
    o.append('  pulling_resistance_unit        : "1kohm";')
    o.append('  time_unit                      : "1ns";')
    o.append('  voltage_unit                   : "1v";')
    o.append("  library_features(report_delay_calculation);")
    o.append("  input_threshold_pct_rise : 50;")
    o.append("  input_threshold_pct_fall : 50;")
    o.append("  output_threshold_pct_rise : 50;")
    o.append("  output_threshold_pct_fall : 50;")
    o.append("  slew_lower_threshold_pct_rise : 20;")
    o.append("  slew_lower_threshold_pct_fall : 20;")
    o.append("  slew_upper_threshold_pct_rise : 80;")
    o.append("  slew_upper_threshold_pct_fall : 80;")
    o.append("  slew_derate_from_library : 1.0;")
    o.append("  nom_process                    : 1.0;")
    o.append("  nom_temperature                : 25.0;")
    o.append("  nom_voltage                    : 1.80;")
    o.append("")
    o.append(f'  cell ("{NAME}") {{')
    o.append(f"    area : {AREA:.3f} ")
    o.append("    is_macro_cell : true;")

    for clk in CLOCKS:
        o.append(f'    pin("{clk}") {{')
        o.append("      direction : input;")
        o.append("      clock : true;")
        o.append(f"      capacitance : {CAP_CLK:.4f};")
        for ttype, rise, fall in (("min_clock_tree_path", CLK_RISE, CLK_FALL),
                                  ("max_clock_tree_path", CLK_RISE + 0.05, CLK_FALL + 0.04)):
            o.append("      timing() {")
            o.append("        timing_sense : positive_unate;")
            o.append(f"        timing_type : {ttype};")
            o.extend(scalar_block("cell_rise", rise))
            o.extend(scalar_block("cell_fall", fall))
            o.append("      }")
        o.append("    }")

    for sel in SELECTS:
        o.append(f'    pin("{sel}") {{')
        o.append("      direction : input;")
        o.append(f"      capacitance : {CAP_IN:.4f};")
        o.append("      timing() {")
        o.append('        related_pin : "clk0";')
        o.append("        timing_type : hold_rising;")
        o.extend(scalar_block("rise_constraint", HOLD))
        o.extend(scalar_block("fall_constraint", HOLD))
        o.append("      }")
        o.append("      timing() {")
        o.append('        related_pin : "clk0";')
        o.append("        timing_type : setup_rising;")
        o.extend(scalar_block("rise_constraint", SETUP))
        o.extend(scalar_block("fall_constraint", SETUP))
        o.append("      }")
        o.append("    }")

    for base, width in INPUTS:
        clk = "clk0"
        for pin in names(base, width):
            o.append(f'    pin("{pin}") {{')
            o.append("      direction : input;")
            o.append(f"      capacitance : {CAP_IN:.4f};")
            o.append("      timing() {")
            o.append(f'        related_pin : "{clk}";')
            o.append("        timing_type : hold_rising;")
            o.extend(scalar_block("rise_constraint", HOLD))
            o.extend(scalar_block("fall_constraint", HOLD))
            o.append("      }")
            o.append("      timing() {")
            o.append(f'        related_pin : "{clk}";')
            o.append("        timing_type : setup_rising;")
            o.extend(scalar_block("rise_constraint", SETUP))
            o.extend(scalar_block("fall_constraint", SETUP))
            o.append("      }")
            o.append("    }")

    for base, width in OUTPUTS:
        for pin in names(base, width):
            o.append(f'    pin("{pin}") {{')
            o.append("      direction : output;")
            o.append(f"      capacitance : {CAP_OUT:.4f};")
            o.append("      timing() {")
            o.append('        related_pin : "clk1";')
            o.append("        timing_type : rising_edge;")
            o.extend(scalar_block("cell_rise", READ_RISE))
            o.extend(scalar_block("rise_transition", CELL_RISE_SLEW))
            o.extend(scalar_block("cell_fall", READ_FALL))
            o.extend(scalar_block("fall_transition", CELL_FALL_SLEW))
            o.append("      }")
            o.append("    }")

    for pwr in ("VDD", "VSS"):
        o.append(f'    pin("{pwr}") {{')
        o.append("      direction : input;")
        o.append("      capacitance : 0.0000;")
        o.append("    }")

    o.append("  }")
    o.append("}")
    dst = Path(__file__).resolve().parent / "models" / f"{NAME}_typ.lib"
    dst.write_text("\n".join(o) + "\n")
    print(f"写出 {dst}（{len(o)} 行，面积 {AREA:.0f} µm²）")


if __name__ == "__main__":
    main()
