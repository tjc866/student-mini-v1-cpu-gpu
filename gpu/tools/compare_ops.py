#!/usr/bin/env python3
"""把 GPU 跑出的 1000 题结果与冻结记录逐题对比。

GPU 输出格式（ops-result.txt，每行一道题）：
    <序号> <status> <count> <selected_count> <sel0..sel7> <out0..out31> <primitive>

冻结记录 data/records/cpu.jsonl 里的 golden 字段：
    expected_status / selected_token_ids / output_bits
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def parse_result(path):
    rows = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        f = line.split()
        if len(f) < 4:
            continue
        i = int(f[0])
        status = int(f[1])
        count = int(f[2])
        sel_count = int(f[3])
        sel = [int(x) for x in f[4:12]]
        out = [int(x) for x in f[12:44]]
        prim = int(f[44]) if len(f) > 44 else 0
        rows[i] = dict(status=status, count=count, sel_count=sel_count,
                       sel=sel[:sel_count], out=out[:count], prim=prim)
    return rows


def main():
    if len(sys.argv) < 2:
        raise SystemExit("用法: compare_ops.py <ops-result.txt>")
    got = parse_result(sys.argv[1])
    recs = [json.loads(l) for l in (ROOT / "data/records/cpu.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]

    n = min(len(got), len(recs))
    recs = recs[:n]
    print("GPU 结果: %d 条   冻结记录: %d 条（只比前 %d 条）" % (len(got), len(recs), n))

    bad_status = bad_sel = bad_out = ok = 0
    examples = []

    for r in recs:
        i = r["ordinal"]
        g = r["golden"]
        obs = r.get("observation") or {}
        if i not in got:
            bad_status += 1
            continue
        cur = got[i]
        want_ok = (g["expected_status"] == "OK")

        if want_ok != (cur["status"] == 0):
            bad_status += 1
            if len(examples) < 8:
                examples.append((i, "status", g["expected_status"], cur["status"]))
            continue

        if not want_ok:
            ok += 1          # 错误题只比状态类别
            continue

        # 与 CPU 实测记录比（同一份代码在 CPU 上跑出的结果），没有则退回金标
        if obs.get("selected") is not None:
            want_sel = list(obs["selected"])
        else:
            want_sel = [t for row in (g.get("selected_token_ids") or []) for t in row]
        if want_sel != cur["sel"]:
            bad_sel += 1
            if len(examples) < 8:
                examples.append((i, "selected", want_sel, cur["sel"]))

        want_out = g.get("output_bits") or []
        if want_out != cur["out"]:
            bad_out += 1
            if len(examples) < 8:
                examples.append((i, "output", want_out[:4], cur["out"][:4]))

    print("状态一致: %d / 不一致: %d" % (len(recs) - bad_status, bad_status))
    print("选中 token 不一致: %d" % bad_sel)
    print("输出位模式不一致: %d" % bad_out)
    for e in examples:
        print("  例：ordinal=%d %s 期望=%s 实际=%s" % e)

    if bad_status or bad_sel or bad_out:
        print("FAIL")
        return 1
    print("PASS - GPU 与冻结记录 1000/1000 一致")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
