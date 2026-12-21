# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
nl = g.parse_netlist(Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
for p in nl.port_order:
    kind, bits = nl.ports[p]
    print('%-16s %-6s %d  %s .. %s' % (p, kind, len(bits), bits[0], bits[-1]))
