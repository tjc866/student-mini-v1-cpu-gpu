#!/usr/bin/env python3
"""对比两次 1000 题运行：基线 vs 优化后。

用法：
    python3 cpu/tools/compare_two_runs.py --base <基线 console.log> \
        --cand <优化后 console.log> --records data/records/cpu.jsonl

输出：
  - 逐题输出位模式是否完全一致（必须 1000/1000）
  - 每算子周期总和与加速比
  - 变慢超过 5% 的题数（评分要求 0）
"""
import argparse
import json
import re
import statistics
from pathlib import Path

LINE = re.compile(r"STUDENT_CPU ordinal=(\d+) status=(\d+) cycles=(\d+):(\d+) "
                  r"instructions=(\d+):(\d+) .*?bits=([0-9a-f,]*)")


def parse(path):
    out = {}
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        m = LINE.search(line)
        if not m:
            continue
        out[int(m.group(1))] = dict(
            status=int(m.group(2)),
            cycles=(int(m.group(3)) << 32) | int(m.group(4)),
            instructions=(int(m.group(5)) << 32) | int(m.group(6)),
            bits=[int(x, 16) for x in m.group(7).strip(",").split(",") if x],
        )
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--cand", required=True)
    ap.add_argument("--records", required=True)
    args = ap.parse_args()

    base = parse(args.base)
    cand = parse(args.cand)
    records = [json.loads(l) for l in Path(args.records).read_text(encoding="utf-8").splitlines() if l.strip()]
    op_of = {r["ordinal"]: r["case"]["operator"] for r in records}

    print("基线题数: %d   优化后题数: %d" % (len(base), len(cand)))

    bits_bad = [i for i in base if i in cand and base[i]["bits"] != cand[i]["bits"]]
    print("输出位模式一致: %d / 不一致: %d" % (len(base) - len(bits_bad), len(bits_bad)))
    if bits_bad[:5]:
        print("  前几个不一致的 ordinal:", bits_bad[:5])

    rows = []
    for i in sorted(base):
        if i not in cand or base[i]["cycles"] == 0:
            continue
        rows.append((i, op_of.get(i, "?"), base[i]["cycles"], cand[i]["cycles"]))

    print("\n算子 | 题数 | 基线周期 | 优化后 | 加速比 | 平均降幅")
    total_b = total_c = 0
    for op in ("p1", "p2", "p3"):
        sel = [r for r in rows if r[1] == op]
        if not sel:
            continue
        tb = sum(r[2] for r in sel)
        tc = sum(r[3] for r in sel)
        total_b += tb
        total_c += tc
        print("%-4s | %4d | %11d | %10d | %5.3fx | %6.1f%%" % (
            op, len(sel), tb, tc, tb / tc, (1 - tc / tb) * 100))
    if total_b and total_c:
        print("%-4s | %4d | %11d | %10d | %5.3fx | %6.1f%%" % (
            "合计", len(rows), total_b, total_c, total_b / total_c, (1 - total_c / total_b) * 100))

    regress = [r for r in rows if r[3] > r[2] * 1.05]
    print("\n变慢超过 5%% 的题: %d" % len(regress))
    if regress[:5]:
        for r in regress[:5]:
            print("  ordinal=%d %s %d -> %d" % (r[0], r[1], r[2], r[3]))

    faster = [r for r in rows if r[3] < r[2]]
    print("变快的题: %d / %d" % (len(faster), len(rows)))
    if rows:
        ratios = [r[2] / r[3] for r in rows]
        print("几何平均加速比: %.4fx" % statistics.geometric_mean(ratios))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
