# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
pre = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
r = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
# all bit names in the routed netlist (ports + wires buses)
rnames = set()
for n, (hi, lo) in r.buses.items():
    for k in range(lo, hi + 1):
        rnames.add('%s[%d]' % (n, k))
    rnames.add(n)
for p in r.ports:
    rnames.add(p)
print('routed names', len(rnames))
const_bits = []
for lhs, rhs in pre.assigns:
    if len(lhs) != len(rhs):
        continue
    for a, b in zip(lhs, rhs):
        if b in ("1'b0", "1'b1"):
            const_bits.append(a)
hit0 = sum(1 for a in const_bits if a in rnames)
hit1 = sum(1 for a in const_bits if (a + '[0]') in rnames)
print('const bits', len(const_bits), 'exact in routed:', hit0, 'with [0]:', hit1)
miss = [a for a in const_bits if a not in rnames and (a + '[0]') not in rnames]
print('unmatched', len(miss))
for a in miss[:6]:
    print('  ', a[-90:])
