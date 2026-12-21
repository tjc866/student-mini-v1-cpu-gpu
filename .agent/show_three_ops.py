import json
lines = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/data/golden/vectors.jsonl').read().splitlines()
seen = {}
for l in lines:
    d = json.loads(l)
    op = d['case']['operator']
    if op not in seen:
        seen[op] = d['case']
for k, v in seen.items():
    print(k, v.get('id'), v.get('scenario'), v.get('shape'))
