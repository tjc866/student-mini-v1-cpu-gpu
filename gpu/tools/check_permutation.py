#!/usr/bin/env python3
"""判断 GPU 结果是否与某些题错位：把每条 GPU 结果去冻结记录里找匹配的题。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def parse(path):
    rows = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        f = line.split()
        if len(f) < 4:
            continue
        i = int(f[0]); status = int(f[1]); cnt = int(f[2]); sc = int(f[3])
        sel = [int(x) for x in f[4:12]][:sc]
        out = [int(x) for x in f[12:44]][:cnt]
        rows[i] = (status, tuple(sel), tuple(out))
    return rows


def sig(status, sel, out):
    return (status == 0, tuple(sel), tuple(out))


def main():
    got = parse(ROOT / "sources/third_party/src/vortex/build/tests/regression/w8a8ops/ops-result.txt")
    recs = [json.loads(l) for l in (ROOT / "data/records/cpu.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]

    want = {}
    for r in recs:
        g = r["golden"]
        ok = g["expected_status"] == "OK"
        sel = tuple(s[0] for s in (g.get("selected_token_ids") or [])) if ok else ()
        out = tuple(g.get("output_bits") or []) if ok else ()
        want[r["ordinal"]] = (ok, sel, out)

    # 建一个 期望签名 -> 序号 的索引
    index = {}
    for i, w in want.items():
        index.setdefault(w, []).append(i)

    exact = 0
    shifted = 0
    unknown = 0
    shift_samples = []
    for i in sorted(got):
        if got[i] == want.get(i):
            exact += 1
            continue
        cands = index.get(got[i])
        if cands:
            shifted += 1
            if len(shift_samples) < 8:
                shift_samples.append((i, cands[:3]))
        else:
            unknown += 1

    print("完全一致: %d" % exact)
    print("结果等于别的题（错位）: %d" % shifted)
    print("找不到匹配（真算错）: %d" % unknown)
    for s in shift_samples:
        print("  GPU 第 %d 条 == 冻结第 %s 条" % s)
    print("偏移统计:", sorted(set(c - i for i, c in []) ))


if __name__ == "__main__":
    main()
