#!/usr/bin/env python
"""B1.1 逐级对照：STA 路径每一级的单元/延时 ↔ 网表里该单元输出网的扇出。

读取：
  gate/pnr/timing_max.rpt   —— worst setup path（每行 delay arrival edge pin (ref)）
  gate/unit/w8a8_mmio_tie.v  —— 网表（实例 → 输出网；网 → 扇出）
输出：
  gate/logs/b11-stage-compare.txt / .json
"""
import re
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
rpt = (root / "gate/pnr/timing_max.rpt").read_text(encoding="utf-8", errors="ignore")
netlist = (root / "gate/unit/w8a8_mmio_tie.v").read_text(encoding="utf-8", errors="ignore")

# ---- 1) STA 路径：取 worst setup path 的行 ----
# 行样式:  delay  arrival  edge  pin  (cell_type)
pat = re.compile(r"^\s+([\d.]+)\s+([\d.]+)\s+[v^]\s+(\S+)\s+\((\S+)\)\s*$", re.M)
rows = []
for m in pat.finditer(rpt):
    d, arr, pin, ref = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
    if ref.startswith("sky130"):
        rows.append({"delay": d, "arrival": arr, "pin": pin, "ref": ref})
# 只取第一段路径：从第一个 startpoint 到第一个 slack
lines = rpt.splitlines()
start_idx = next((i for i, l in enumerate(lines) if l.startswith("Startpoint")), 0)
end_idx = next((i for i, l in enumerate(lines) if l.lower().startswith("slack")), len(lines))
seg = "\n".join(lines[start_idx:end_idx])
rows = []
for m in pat.finditer(seg):
    d, arr, pin, ref = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
    if ref.startswith("sky130"):
        rows.append({"delay": d, "arrival": arr, "pin": pin, "ref": ref})

print(f"STA 路径单元数 = {len(rows)}, 末到达 = {rows[-1]['arrival'] if rows else 0}")

# ---- 2) 网表：实例 → 输出网 ----
# 简化：把每个 cell 块拆出来（块以 ");" 结束）
inst_out = {}
cell_block = re.compile(r"(sky130_\w+)\s+(\S+)\s*\(([^;]*?)\)\s*;", re.S)
for m in cell_block.finditer(netlist):
    ref, inst, body = m.group(1), m.group(2), m.group(3)
    pins = re.findall(r"\.(\w+)\s*\(\s*([^()\s]+)\s*\)", body)
    for p, net in pins:
        if p in ("Y", "Q", "Q_N", "QN", "COUT", "S", "HI", "LO"):
            inst_out[inst] = net
            break

# ---- 3) 扇出统计（复用 fanout 逻辑）----
pin_net = re.compile(r"\.\w+\s*\(\s*([^()\s]+)\s*\)")
counts = Counter()
for m in pin_net.finditer(netlist):
    net = m.group(1).strip()
    if net.startswith("1'b") or net.startswith("1'h"):
        continue
    counts[net] += 1

fanout = {n: max(c - 1, 0) for n, c in counts.items()}

# ---- 4) 逐级对照 ----
# 逻辑努力 g（sky130 常见单元近似）
G = {
    "inv": 1.0, "buf": 1.0, "clkinv": 1.0, "clkbuf": 1.0,
    "nand2": 4/3, "nand3": 5/3, "nand4": 2.0,
    "nor2": 5/3, "nor3": 7/3, "nor4": 3.0,
    "and2": 4/3, "or2": 5/3,
    "xor2": 2.0, "xnor2": 2.0,
    "mux2": 2.0, "mux4": 3.0,
    "a21oi": 2.0, "o21ai": 2.0, "a22oi": 2.5, "o22ai": 2.5,
    "dfrtp": 1.5, "dfxtp": 1.5, "dfstp": 1.5,
    "conb": 1.0,
}
TAU = 0.02  # ns，sky130 tt
P = 1.0

def g_of(ref):
    base = ref.replace("sky130_fd_sc_hd__", "")
    # 去掉驱动强度后缀 _1 _2 x4 等
    base = re.sub(r"_?[0-9]+$", "", base)
    base = re.sub(r"x\d+$", "", base)
    for k in sorted(G, key=len, reverse=True):
        if base.startswith(k):
            return G[k]
    return 1.4

out_rows = []
for r in rows:
    inst = r["pin"].split("/")[0]
    net = inst_out.get(inst)
    h = fanout.get(net, 0) if net else 0
    g = g_of(r["ref"])
    d_hand = (P + g * h) * TAU
    out_rows.append({**r, "net": net, "h": h, "g": g, "d_hand": d_hand})

# 汇总
sum_sta = sum(r["delay"] for r in out_rows)
sum_hand = sum(r["d_hand"] for r in out_rows)
matched = [r for r in out_rows if r["net"]]
print(f"能对上网的级数 = {len(matched)}/{len(out_rows)}")
print(f"STA 总延时 = {sum_sta:.2f} ns")
print(f"手算总延时（p+g·h)τ = {sum_hand:.2f} ns")
print(f"平均扇出（路径上）= {sum(r['h'] for r in out_rows)/max(len(out_rows),1):.2f}")
print(f"最大扇出（路径上）= {max((r['h'] for r in out_rows), default=0)}")

# 写前 20 级对照
with open(root / "gate/logs/b11-stage-compare.txt", "w", encoding="utf-8") as f:
    f.write("级 | 单元引脚 | cell_type | STA延时ns | 扇出h | g | 手算(p+gh)τ ns | 差\n")
    for i, r in enumerate(out_rows[:20]):
        diff = r["d_hand"] - r["delay"]
        f.write(f"{i:3d} | {r['pin']} | {r['ref'].replace('sky130_fd_sc_hd__','')} | "
                f"{r['delay']:7.3f} | {r['h']:4d} | {r['g']:.2f} | {r['d_hand']:7.3f} | {diff:+7.3f}\n")
    f.write(f"\n合计: STA={sum_sta:.2f} ns  手算={sum_hand:.2f} ns  级数={len(out_rows)}\n")

json.dump({
    "stages": len(out_rows),
    "sta_total_ns": sum_sta,
    "hand_total_ns": sum_hand,
    "avg_fanout_on_path": sum(r["h"] for r in out_rows) / max(len(out_rows), 1),
    "max_fanout_on_path": max((r["h"] for r in out_rows), default=0),
    "tau_ns": TAU,
    "first20": out_rows[:20],
}, open(root / "gate/logs/b11-stage-compare.json", "w"), indent=2)
print("→ gate/logs/b11-stage-compare.txt / .json")
