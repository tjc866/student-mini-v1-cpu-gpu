#!/usr/bin/env python
"""从门级网表统计每个网的扇出 → 支撑 B1.1 的"逐级"段（h 的实际分布）。"""
import re
import statistics
import sys
import json
from collections import Counter
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
netlist = root / "gate/unit/w8a8_mmio_tie.v"
text = netlist.read_text(encoding="utf-8", errors="ignore")

# 统计所有 .PIN(net) 里出现的 net 名字
pin_net = re.compile(r"\.\w+\s*\(\s*([^()\s]+)\s*\)")
counts = Counter()
for m in pin_net.finditer(text):
    net = m.group(1).strip()
    if not net or net.startswith("1'b") or net.startswith("1'h"):
        continue
    counts[net] += 1

# 扇出 = 该 net 被作为输入引用的次数；近似用总引用次数 - 1（驱动端）
fanouts = []
for net, c in counts.items():
    f = c - 1
    if f >= 0:
        fanouts.append(f)

n = len(fanouts)
total = sum(fanouts)
fanouts_sorted = sorted(fanouts)
print(f"网表: {netlist.name}")
print(f"有驱动的网: {n}")
print(f"扇出总和: {total}")
print(f"平均扇出 = {total/n:.2f}")
print(f"中位扇出 = {statistics.median(fanouts):.0f}")
print(f"最大扇出 = {max(fanouts)}")
print(f"扇出=1 的网: {sum(1 for f in fanouts if f==1)} ({100*sum(1 for f in fanouts if f==1)/n:.1f}%)")
print(f"扇出<=2 的网: {sum(1 for f in fanouts if f<=2)} ({100*sum(1 for f in fanouts if f<=2)/n:.1f}%)")
print(f"扇出>=10 的网: {sum(1 for f in fanouts if f>=10)} ({100*sum(1 for f in fanouts if f>=10)/n:.1f}%)")
print(f"扇出>=25 的网: {sum(1 for f in fanouts if f>=25)} ({100*sum(1 for f in fanouts if f>=25)/n:.1f}%)")
print(f"扇出>=50 的网: {sum(1 for f in fanouts if f>=50)} ({100*sum(1 for f in fanouts if f>=50)/n:.1f}%)")
print(f"扇出>=81 的网: {sum(1 for f in fanouts if f>=81)} ({100*sum(1 for f in fanouts if f>=81)/n:.1f}%)")
top = counts.most_common(5)
print("引用最多的 5 个网:", [(k, v - 1) for k, v in top])

out = {
    "netlist": str(netlist.name),
    "nets": n, "fanout_sum": total, "fanout_mean": total / n,
    "fanout_median": statistics.median(fanouts), "fanout_max": max(fanouts),
    "frac_fanout_1": sum(1 for f in fanouts if f == 1) / n,
    "frac_fanout_ge_10": sum(1 for f in fanouts if f >= 10) / n,
    "frac_fanout_ge_25": sum(1 for f in fanouts if f >= 25) / n,
    "frac_fanout_ge_81": sum(1 for f in fanouts if f >= 81) / n,
}
(root / "gate/logs/fanout-stats.json").write_text(json.dumps(out, indent=2))
print("→ gate/logs/fanout-stats.json")
