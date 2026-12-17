#!/usr/bin/env python3
"""GPU lane RTL dump -> gatesim trace（与 179-gpu-redo.sh 内的转换一致）。"""
import sys
from pathlib import Path

INPUTS = [("rst_ni", 1), ("en_i", 1), ("in_valid_i", 1), ("in_op_i", 2), ("in_value_i", 64), ("in_scale_i", 32)]
OUTPUTS = [("out_valid_o", 1), ("out_result_o", 32), ("out_status_o", 2)]


def main(src, dst):
    lines = ["L C clk_i 1"] + [f"L I {n} {w}" for n, w in INPUTS] + \
            [f"L O {n} {w}" for n, w in OUTPUTS]
    li = lo = None
    cyc = 0
    n = 0
    for raw in Path(src).read_text().splitlines():
        p = raw.split()
        if len(p) != 9:
            continue
        cyc = int(p[0]); n += 1
        rst, iv, op, val, sc, ov, res, st = (int(p[i]) for i in range(1, 9))
        vin = 0
        for name, w in INPUTS:
            v = {"rst_ni": rst, "en_i": 1, "in_valid_i": iv, "in_op_i": op,
                 "in_value_i": val, "in_scale_i": sc}[name]
            vin = (vin << w) | (v & ((1 << w) - 1))
        vout = 0
        for name, w in OUTPUTS:
            v = {"out_valid_o": ov, "out_result_o": res, "out_status_o": st}[name]
            vout = (vout << w) | (v & ((1 << w) - 1))
        if vin != li:
            lines.append(f"I {cyc} {vin:x}"); li = vin
        if vout != lo:
            lines.append(f"O {cyc} {vout:x}"); lo = vout
    lines.append(f"E {cyc + 1}")
    Path(dst).write_text("\n".join(lines) + "\n")
    print(f"  轨迹 {n} 周期")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
