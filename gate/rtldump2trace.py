#!/usr/bin/env python3
"""rtl_dump.txt → gatesim 轨迹（单元 w8a8_mmio）。

rtl_dump 每行：cycle rst_ni cyc_i stb_i sel_i we_i adr_i dat_i dat_o ack_o
"""
import sys
from pathlib import Path

INPUTS = [("rst_ni", 1), ("cyc_i", 1), ("stb_i", 1), ("sel_i", 1),
          ("we_i", 1), ("adr_i", 30), ("dat_i", 32)]
OUTPUTS = [("dat_o", 32), ("ack_o", 1)]

def main():
    src, dst = sys.argv[1], sys.argv[2]
    lines = ["L C clk_i 1",
             *[f"L I {n} {w}" for n, w in INPUTS],
             *[f"L O {n} {w}" for n, w in OUTPUTS]]
    last_i = last_o = None
    cycle = 0
    n = 0
    for raw in Path(src).read_text().splitlines():
        p = raw.split()
        if len(p) != 10:
            continue
        cycle = int(p[0])
        rst, cyc, stb, sel, we = (int(p[i]) for i in range(1, 6))
        adr, dat_i, dat_o, ack = (int(p[i]) for i in range(6, 10))
        n += 1
        vin = 0
        for name, w in INPUTS:
            v = {"rst_ni": rst, "cyc_i": cyc, "stb_i": stb, "sel_i": sel,
                 "we_i": we, "adr_i": adr, "dat_i": dat_i}[name]
            vin = (vin << w) | (v & ((1 << w) - 1))
        vout = 0
        for name, w in OUTPUTS:
            v = {"dat_o": dat_o, "ack_o": ack}[name]
            vout = (vout << w) | (v & ((1 << w) - 1))
        if vin != last_i:
            lines.append(f"I {cycle} {vin:x}")
            last_i = vin
        if vout != last_o:
            lines.append(f"O {cycle} {vout:x}")
            last_o = vout
    lines.append(f"E {cycle + 1}")
    Path(dst).write_text("\n".join(lines) + "\n")
    print(f"{dst}: {n} 周期，{len(lines)} 行")

if __name__ == "__main__":
    main()
