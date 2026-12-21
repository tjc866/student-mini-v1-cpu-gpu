# -*- coding: utf-8 -*-
import sys
from collections import defaultdict
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
nl = g.parse_netlist(Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
seen = {}
for cell, inst, pins in nl.instances:
    if cell.startswith('VX_RAM_'):
        w = {p: len(v) for p, v in pins.items()}
        seen.setdefault(cell, set()).add(tuple(sorted(w.items())))
for c, s in seen.items():
    print(c)
    for t in s:
        print('   ', dict(t))
