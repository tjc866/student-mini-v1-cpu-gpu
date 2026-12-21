# -*- coding: utf-8 -*-
import re
l = [x for x in open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/gatesim_dump_c0_0.log') if x.startswith('DUMP 0 ')][0]
toks = l.split()[2:]
odds = [t for t in toks if '=' not in t or t.split('=')[1] not in ('0', '1')]
print('tokens', len(toks), 'odd', len(odds))
print(odds[:20])
print('sample around 846120:')
for i, t in enumerate(toks):
    if t.startswith('846120'):
        print(i, toks[i - 3:i + 4])
