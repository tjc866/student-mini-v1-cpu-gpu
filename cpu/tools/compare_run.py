#!/usr/bin/env python3
"""把 1000 题仿真的输出与冻结记录逐条比对，并做性能汇总。

输入：
  --console  仿真打印的 console.log（含 STUDENT_CPU ordinal=... bits=...）
  --records  data/records/cpu.jsonl（冻结的 golden）

输出：一致性统计 + 每算子周期汇总，可直接贴进报告。
"""
import argparse
import json
import re
import statistics
from pathlib import Path

LINE = re.compile(r"STUDENT_CPU ordinal=(\d+) status=(\d+) cycles=(\d+):(\d+) "
                  r"instructions=(\d+):(\d+) .*?bits=([0-9a-f,]*)")


def parse_console(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        m = LINE.search(line)
        if not m:
            continue
        rows.append(dict(
            ordinal=int(m.group(1)),
            status=int(m.group(2)),
            cycles=(int(m.group(3)) << 32) | int(m.group(4)),
            instructions=(int(m.group(5)) << 32) | int(m.group(6)),
            bits=[int(x, 16) for x in m.group(7).strip(",").split(",") if x],
        ))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--console", required=True)
    ap.add_argument("--records", required=True)
    args = ap.parse_args()

    sim = parse_console(args.console)
    frozen = [json.loads(l) for l in Path(args.records).read_text(encoding="utf-8").splitlines() if l.strip()]

    print("仿真记录: %d 条" % len(sim))
    print("冻结记录: %d 条" % len(frozen))
    if len(sim) != len(frozen):
        print("!! 数量不一致，后面的逐条比对按较短的来")

    status_bad = [r for r in sim if r["status"] != 0]
    print("status != 0 的题: %d" % len(status_bad))

    bits_ok = bits_bad = 0
    first_bad = None
    for got, ref in zip(sim, frozen):
        want = (ref.get("observation") or {}).get("actual_bits")
        if want is None:
            continue
        if got["bits"] == [int(x) & 0xFFFF for x in want]:
            bits_ok += 1
        else:
            bits_bad += 1
            if first_bad is None:
                first_bad = (got["ordinal"], got["bits"], want)
    print("输出位模式一致: %d / 不一致: %d" % (bits_ok, bits_bad))
    if first_bad:
        print("  第一条不一致: ordinal=%d got=%s want=%s" % first_bad)

    # 每算子周期（100 个 case × 10 seed = 1000 条，按 ordinal 顺序对应）
    per_op = {}
    for got, ref in zip(sim, frozen):
        op = (ref.get("case") or {}).get("operator", "?")
        per_op.setdefault(op, []).append(got["cycles"])
    print("\n算子 | 题数 | 周期总和 | 平均 | 中位数")
    total = 0
    for op in ("p1", "p2", "p3"):
        if op not in per_op:
            continue
        vals = per_op[op]
        total += sum(vals)
        print("%-4s | %4d | %12d | %9.0f | %9.0f" % (
            op, len(vals), sum(vals), statistics.fmean(vals), statistics.median(vals)))
    print("合计周期: %d" % total)
    sim_total = sum(r["cycles"] for r in sim)
    print("仿真周期总和: %d（与上行的差应只来自未匹配的算子）" % sim_total)

    slow = [r for r in sim if r["cycles"] == 0]
    print("\n周期为 0 的题: %d" % len(slow))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
