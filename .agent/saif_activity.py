#!/usr/bin/env python
"""从 gatesim 的 window.saif 统计翻转率 α，用于 B1.3 功耗手算。

SAIF 格式：每个 NET 一行 (name (T0 ..) (T1 ..) (TZ ..) (TX ..) (TB ..) (TC n))
TC = 该网的翻转次数。
DURATION = 12650000 ps；timescale 1 ps；时钟周期 10000 ps → 1265 个周期。
α = TC / (2 × 周期数)（一个周期最多一次上升 + 一次下降）
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
saif = root / "gate/unit-tb/out/window.saif"
text = saif.read_text(encoding="utf-8", errors="ignore")

m = re.search(r"\(DURATION\s+(\d+)\)", text)
duration_ps = int(m.group(1)) if m else 0
m2 = re.search(r"\(TIMESCALE\s+(\d+)(\w+)\)", text)
ts_unit = m2.group(2) if m2 else "ps"
# 归一成 ps
scale = {"ps": 1, "ns": 1000, "fs": 0.001}.get(ts_unit, 1)
duration_ps = duration_ps * scale
period_ps = 10000  # 100 MHz
cycles = duration_ps / period_ps

tcs = []
net_re = re.compile(r"\(([A-Za-z0-9_\[\]\.]+)\s*\(T0\s+\d+\)\s*\(T1\s+\d+\)\s*\(TZ\s+\d+\)\s*\(TX\s+\d+\)\s*\(TB\s+\d+\)\s*\(TC\s+(\d+)\)")
for mm in net_re.finditer(text):
    tcs.append((mm.group(1), int(mm.group(2))))

n = len(tcs)
total_tc = sum(t for _, t in tcs)
nonzero = [t for _, t in tcs if t > 0]
print(f"DURATION = {duration_ps} ps → {cycles:.0f} 周期（100 MHz）")
print(f"NET 数 = {n}，非零翻转 = {len(nonzero)}")
print(f"TC 总和 = {total_tc}")
if cycles > 0:
    a_avg = total_tc / (2 * cycles * max(n, 1))
    print(f"平均 α = TC除以(2*周期*NET) = {a_avg:.5f}")
    a_nonzero = sum(nonzero) / (2 * cycles * max(len(nonzero), 1))
    print(f"非零翻转网的平均 α = {a_nonzero:.5f}")
    cs = sorted(nonzero)
    if cs:
        import statistics
        print(f"非零 TC: 最小 {cs[0]}  中位 {statistics.median(cs):.0f}  最大 {cs[-1]}")
    # 直方图
    buckets = [0, 1, 10, 100, 1000, 10000, 10**9]
    for i in range(len(buckets) - 1):
        c = sum(1 for t in nonzero if buckets[i] <= t < buckets[i + 1])
        print(f"  TC [{buckets[i]}, {buckets[i+1]}) : {c}")

# 输出汇总 JSON
import json
out = {
    "duration_ps": duration_ps,
    "cycles": cycles,
    "nets": n,
    "nets_toggling": len(nonzero),
    "total_tc": total_tc,
    "alpha_avg_all": (total_tc / (2 * cycles * max(n, 1))) if cycles else None,
    "alpha_avg_toggling": (sum(nonzero) / (2 * cycles * max(len(nonzero), 1))) if cycles else None,
}
(root / "gate/logs/saif-activity.json").write_text(json.dumps(out, indent=2))
print("→ gate/logs/saif-activity.json")
