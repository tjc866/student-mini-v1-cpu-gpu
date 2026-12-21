# -*- coding: utf-8 -*-
import json
d = json.load(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/out-vortex/gatesim.json'))
for k in ('cycles', 'checked_cycles', 'mismatched_cycles', 'first_mismatch_cycle', 'first_mismatch_bits', 'races', 'nets', 'elements', 'flops', 'macros'):
    print(k, ':', d[k])
print('--- mismatch.log head ---')
for i, l in enumerate(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/out-vortex/mismatch.log')):
    print(l.rstrip()[:400])
    if i >= 4:
        break
