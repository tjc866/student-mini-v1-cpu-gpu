# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
print('marker count', txt.count('restored constant tie-offs'))
print('constant assigns total', len(re.findall(r"(?m)^\s*assign [^\n]*1'b[01];", txt)))
print('total assigns', len(re.findall(r'(?m)^\s*assign[^\n]*$', txt)))
# duplicates?
lhs = re.findall(r"(?m)^\s*assign (.*?) = ", txt)
from collections import Counter
c = Counter(lhs)
dup = [(k, v) for k, v in c.items() if v > 1]
print('duplicate lhs', len(dup))
for k, v in dup[:5]:
    print('  ', v, k[:90])
