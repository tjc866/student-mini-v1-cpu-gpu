#!/usr/bin/env python3
"""定位两次运行之间输出位模式不一致的题，并归类。"""
import collections
import json
import re
import sys
from pathlib import Path

LINE = re.compile(r"STUDENT_CPU ordinal=(\d+) status=(\d+) cycles=(\d+):(\d+).*?bits=([0-9a-f,]*)")


def parse(path):
    out = {}
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        m = LINE.search(line)
        if m:
            out[int(m.group(1))] = [int(x, 16) for x in m.group(5).strip(",").split(",") if x]
    return out


def main():
    base = parse(sys.argv[1])
    cand = parse(sys.argv[2])
    recs = [json.loads(l) for l in Path(sys.argv[3]).read_text(encoding="utf-8").splitlines() if l.strip()]
    op = {r["ordinal"]: r["case"]["operator"] for r in recs}
    cid = {r["ordinal"]: r["case"]["id"] for r in recs}
    shapes = {r["ordinal"]: json.dumps(r["case"].get("shape"), ensure_ascii=False) for r in recs}

    bad = [i for i in sorted(base) if i in cand and base[i] != cand[i]]
    print("不一致总数:", len(bad))
    print("按算子:", dict(collections.Counter(op[i] for i in bad)))
    if bad:
        print("ordinal 范围:", min(bad), "..", max(bad))
        print("不同 case 数:", len({cid[i] for i in bad}))
        print("\n前 12 条：")
        for i in bad[:12]:
            print("  ordinal=%-4d %-14s %s" % (i, cid[i], shapes[i]))
            print("     基线 :", base[i][:6], "... 共", len(base[i]))
            print("     优化 :", cand[i][:6], "... 共", len(cand[i]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
