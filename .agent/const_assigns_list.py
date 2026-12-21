# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
pre = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
const_bits = []
for lhs, rhs in pre.assigns:
    if len(lhs) != len(rhs):
        continue
    for a, b in zip(lhs, rhs):
        if b in ("1'b0", "1'b1"):
            const_bits.append((a, b[-1]))
print('constant-driven nets:', len(const_bits))
for a, b in const_bits[:20]:
    print(' ', b, a)
esc = [a for a, _ in const_bits if '.' in a]
print('escaped-name count:', len(esc))
