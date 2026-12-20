# -*- coding: utf-8 -*-
import json
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
d = json.loads(open(ROOT + 'data/golden/vectors.jsonl').readline())
print('top', list(d.keys()))
print('case', json.dumps(d['case'])[:600])
print('inputs keys', list(d['inputs'].keys())[:20])
print('golden keys', list(d['golden'].keys())[:10] if isinstance(d['golden'], dict) else type(d['golden']))
