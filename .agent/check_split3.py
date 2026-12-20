# -*- coding: utf-8 -*-
import json
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
for line in open(ROOT + 'data/golden/vectors.jsonl'):
    d = json.loads(line); c = d['case']; sh = c.get('shape', {})
    if sh.get('splits') == 3 or sh.get('splits') == '3':
        print(c.get('id'), c.get('operator'), c.get('scenario'), sh)
print('---- sample splits!=1 ----')
n = 0
for line in open(ROOT + 'data/golden/vectors.jsonl'):
    d = json.loads(line); c = d['case']; sh = c.get('shape', {})
    if sh.get('splits') in (2, 4):
        print(c.get('id'), c.get('operator'), c.get('scenario'), sh); n += 1
        if n > 6: break
