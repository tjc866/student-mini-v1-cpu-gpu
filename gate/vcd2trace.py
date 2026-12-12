#!/usr/bin/env python3
"""把 Verilator 的 VCD 转成 gatesim 的激励轨迹。

轨迹格式（见 sources/tools/gatesim/gatesim.cpp）：
    L C <clock> 1
    L I <port> <width>      # 输入端口（按此顺序拼接，MSB 优先）
    L O <port> <width>      # 输出端口
    I <cycle> <hex>         # 整组输入
    O <cycle> <hex>         # 期望输出
    E <cycle>

用法：
    python3 gate/vcd2trace.py <sim.vcd> <out.trace> [--reset-cycles N]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# 门级网表 cpu_student_mini_physical_top_asic 的端口（方向 + 位宽）
# 名字与 VCD 中的层次名一致（VCD 里就在 sim 作用域下，直接可见）
INPUTS = [
    ("asic_reset_i", 1),                      # VCD 里没有，由脚本生成
    ("build_soc_coursesimsoc_dfi_p0_rddata", 128),
    ("build_soc_coursesimsoc_dfi_p0_rddata_valid", 1),
    ("serial_sink_data", 8),
    ("serial_sink_valid", 1),
    ("serial_source_ready", 1),
]
OUTPUTS = [
    ("build_soc_coursesimsoc_dfi_p0_act_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_cas_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_cke", 1),
    ("build_soc_coursesimsoc_dfi_p0_cs_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_odt", 1),
    ("build_soc_coursesimsoc_dfi_p0_ras_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_rddata_en", 1),
    ("build_soc_coursesimsoc_dfi_p0_reset_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_we_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_wrdata_en", 1),
    ("build_soc_coursesimsoc_dfi_p0_address", 13),
    ("build_soc_coursesimsoc_dfi_p0_bank", 2),
    ("build_soc_coursesimsoc_dfi_p0_wrdata", 128),
    ("build_soc_coursesimsoc_dfi_p0_wrdata_mask", 16),
    ("serial_sink_ready", 1),
    ("serial_source_data", 8),
    ("serial_source_valid", 1),
    ("sim_trace", 1),
]
CLOCK = "sys_clk"

VAR_RE = re.compile(r"\$var\s+\w+\s+(\d+)\s+(\S+)\s+([^\s\[]+)")


def parse_header(lines):
    """返回 name -> (vcd_id, width)。只保留我们关心的信号。"""
    want = {n: w for n, w in INPUTS + OUTPUTS if n != "asic_reset_i"}
    want[CLOCK] = 1
    ids, cur_width = {}, {}
    for line in lines:
        line = line.strip()
        if line.startswith("$enddefinitions"):
            break
        m = VAR_RE.match(line)
        if m:
            w, vid, name = m.group(1), m.group(2), m.group(3)
            if name in want:
                ids[name] = vid
                cur_width[name] = int(w)
    missing = [n for n in want if n not in ids]
    if missing:
        print("警告：VCD 中缺少信号", missing, file=sys.stderr)
    return ids, cur_width


def parse_values(lines, ids):
    """返回 [(time, {name: value})]，只记录关心信号的变化。"""
    id2name = {v: k for k, v in ids.items()}
    events, t, cur = [], 0, {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line[0] == "#":
            t = int(line[1:])
        elif line[0] in "01xzXZ":
            vid = line[1:]
            name = id2name.get(vid)
            if name:
                cur[name] = 1 if line[0] == "1" else 0
                events.append((t, dict(cur)))
        elif line[0] in "bB":
            parts = line[1:].split()
            if len(parts) != 2:
                continue
            bits, vid = parts
            name = id2name.get(vid)
            if name:
                cur[name] = int(bits.replace("x", "0").replace("z", "0"), 2)
                events.append((t, dict(cur)))
    return events


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vcd")
    ap.add_argument("out")
    ap.add_argument("--reset-cycles", type=int, default=16)
    args = ap.parse_args()

    lines = Path(args.vcd).read_text(errors="replace").splitlines()
    ids, widths = parse_header(lines)
    events = parse_values(lines, ids)
    print(f"VCD 事件 {len(events)} 条，信号 {len(ids)} 个")

    # 按 sys_clk 上升沿切周期
    state, cycles = {}, []
    for t, snap in events:
        prev = state.get(CLOCK, 0)
        state.update(snap)
        if state.get(CLOCK, 0) == 1 and prev == 0:
            cycles.append(dict(state))
    print(f"检测到 {len(cycles)} 个时钟上升沿")

    if not cycles:
        print("没有时钟沿，无法生成轨迹", file=sys.stderr)
        return 1

    def pack(names_widths, snap):
        """按端口顺序拼接，端口内 MSB 优先，整体拼成一个整数。"""
        value = 0
        for name, w in names_widths:
            v = snap.get(name, 0) & ((1 << w) - 1)
            value = (value << w) | v
        return value

    total_in = sum(w for _, w in INPUTS)
    total_out = sum(w for _, w in OUTPUTS)

    out = []
    out.append(f"L C {CLOCK} 1")
    for name, w in INPUTS:
        out.append(f"L I {name} {w}")
    for name, w in OUTPUTS:
        out.append(f"L O {name} {w}")

    last_in = last_out = None
    for k, snap in enumerate(cycles):
        s = dict(snap)
        s["asic_reset_i"] = 1 if k < args.reset_cycles else 0
        vi = pack(INPUTS, s)
        vo = pack(OUTPUTS, s)
        if vi != last_in:
            out.append(f"I {k} {vi:0{(total_in + 3) // 4}x}")
            last_in = vi
        if vo != last_out:
            out.append(f"O {k} {vo:0{(total_out + 3) // 4}x}")
            last_out = vo
    out.append(f"E {len(cycles)}")

    Path(args.out).write_text("\n".join(out) + "\n")
    print(f"写出 {args.out}：{len(cycles)} 周期，输入 {total_in} 位，输出 {total_out} 位")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
