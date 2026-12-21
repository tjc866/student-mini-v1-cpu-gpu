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
shown = 0
for n in ia:
    cell, pa = ia[n]
    if not cell.startswith('VX_RAM_'):
        continue
    cb, pb = ib[n]
    for p in ('wren', 'wdata', 'rdata', 'addr'):
        x = pa.get(p, []); y = pb.get(p, [])
        same = x == y
        if not same and shown < 12:
            print(cell, n[-40:], 'pin', p, 'same' if same else 'DIFF')
            print('  pre   ', [s.split('.')[-1] for s in x[:6]])
            print('  routed', [s.split('.')[-1] for s in y[:6]])
            shown += 1
print('shown', shown)
