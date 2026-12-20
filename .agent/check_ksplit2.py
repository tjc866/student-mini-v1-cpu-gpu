# -*- coding: utf-8 -*-
# A1.2: K<=4 / split in {1,2,4} coverage in the 1000-question golden cases.
import json
from collections import Counter
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
topk = Counter(); splits = Counter(); shapes = Counter(); scen = Counter()
for line in open(ROOT + 'data/golden/vectors.jsonl'):
    d = json.loads(line)
    c = d['case']
    sh = c.get('shape', {})
    scen[c.get('scenario')] += 1
    for k, v in sh.items():
        shapes[k + '=' + str(v)] += 1
    if 'topk' in sh:
        topk[sh['topk']] += 1
    for key in ('splits', 'split', 'stages'):
        if key in sh:
            splits[str(sh[key])] += 1
    if 'splits' in c:
        splits[str(c['splits'])] += 1
print('topk', dict(topk))
print('splits', dict(splits))
print('scenarios', dict(scen))
print('shape keys', sorted(set(k.split('=')[0] for k in shapes)))
