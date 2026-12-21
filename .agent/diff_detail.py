# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
a = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
b = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
ia = {name: (cell, pins) for cell, name, pins in a.instances}
ib = {name: (cell, pins) for cell, name, pins in b.instances}
for n in ('_0547161_', '_0547188_'):
    ca, pa = ia[n]; cb, pb = ib[n]
    print(n, 'pre pins', {p: pa[p] for p in pa})
    print(n, 'routed', {p: pb[p] for p in pb})
