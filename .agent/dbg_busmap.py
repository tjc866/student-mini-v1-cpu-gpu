# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
pre = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
rt = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
for d, tag in ((pre.buses, 'PRE'), (rt.buses, 'RT')):
    ks = [k for k in d if k.endswith('bank.dat_in')][:3]
    for k in ks:
        print(tag, repr(k[-60:]), d[k])
    ks2 = [k for k in d if k.endswith('bank.reg_s0.data_out')][:2]
    for k in ks2:
        print(tag, repr(k[-60:]), d[k])
