# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
nl = g.parse_netlist(Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v'), 'Vortex')
print('instances', len(nl.instances), 'ports', len(nl.port_order))
for cell, inst, pins in nl.instances:
    if cell.startswith('VX_RAM_'):
        print(cell, inst[:60], {p: len(v) for p, v in pins.items()})
