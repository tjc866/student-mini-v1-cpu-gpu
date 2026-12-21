import json
lines = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/data/golden/vectors.jsonl').read().splitlines()
for i in [0, 1, 8, 9, 10, 11, 12]:
    d = json.loads(lines[i])
    print(i, d['case']['id'], d['case']['operator'], d['case']['scenario'], d['case']['shape'], 'seed', d['seed'])
