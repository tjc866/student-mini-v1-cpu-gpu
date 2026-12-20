# -*- coding: utf-8 -*-
# Check K / split coverage in the golden vector file (A1.2: K<=4, split in {1,2,4}).
import json
from collections import Counter
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
p = ROOT/'data/golden/vectors.jsonl'
lines = p.read_text().splitlines()
print('records', len(lines))
r0 = json.loads(lines[0])
print('keys', list(r0.keys())[:20])
ks = Counter(); sp = Counter(); ops = Counter()
for l in lines:
    d = json.loads(l)
    case = d.get('case', d)
    ks[str(case.get('k', d.get('k')))] += 1
    sp[str(case.get('split', d.get('split')))] += 1
    ops[str(case.get('operator', d.get('operator')))] += 1
print('K', dict(ks))
print('split', dict(sp))
print('operators', dict(ops))
