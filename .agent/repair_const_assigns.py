# -*- coding: utf-8 -*-
# OpenROAD's netlist round-trip dropped every constant-driven net (assign ... = 1'b0/1'b1).
# Restore them into vortex_ramfull_routed_fix.v so gatesim sees the same tie-offs as the mapped netlist.
import re, sys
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
print('constant-driven nets', len(const_bits))

def vsel(name):
    m = re.match(r'(.*)\[(\d+)\]$', name)
    if not m:
        return '\\' + name + ' '
    base, idx = m.group(1), m.group(2)
    if re.match(r'^[A-Za-z_][\w$]*$', base):
        return base + '[' + idx + ']'
    return '\\' + base + ' [' + idx + ']'

lines = ['  assign %s = 1\'b%s;' % (vsel(a), b) for a, b in const_bits]
p = Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v')
txt = p.read_text()
anchor = '\nendmodule'
i = txt.rfind(anchor)
assert i > 0
new = txt[:i] + '\n  // restored constant tie-offs (dropped by the OpenROAD netlist round-trip)\n' + '\n'.join(lines) + '\n' + txt[i:]
p.write_text(new)
print('wrote', len(lines), 'assigns; size', len(new))
