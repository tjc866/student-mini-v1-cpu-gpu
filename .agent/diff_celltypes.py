# -*- coding: utf-8 -*-
import sys
from collections import Counter
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
a = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
b = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
ca = Counter(c for c, _, _ in a.instances)
cb = Counter(c for c, _, _ in b.instances)
print('pre', sum(ca.values()), 'routed', sum(cb.values()))
allc = sorted(set(ca) | set(cb))
d = [(c, ca.get(c, 0), cb.get(c, 0)) for c in allc if ca.get(c, 0) != cb.get(c, 0)]
print('types differing:', len(d))
for c, x, y in d[:20]:
    print('%6d %6d  %s' % (x, y, c))
print('assigns pre', len(a.assigns), 'routed', len(b.assigns))
