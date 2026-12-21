# -*- coding: utf-8 -*-
# Learn the pre-route -> routed net-name mapping from the (instance,pin) connection bit order,
# then rewrite the constant tie-offs with routed names.
import re, sys
from collections import defaultdict
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
pre = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
rt = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
ia = {name: (cell, pins) for cell, name, pins in pre.instances}
ib = {name: (cell, pins) for cell, name, pins in rt.instances}
ren = {}
conflict = 0
for n in sorted(set(ia) & set(ib)):
    ca, pa = ia[n]
    cb, pb = ib[n]
    for p in pa:
        if p not in pb:
            continue
        la, lb = pa[p], pb[p]
        if len(la) != len(lb):
            continue
        for a, b in zip(la, lb):
            if a == b:
                continue
            if a not in ren:
                ren[a] = b
            elif ren[a] != b:
                conflict += 1
print('renamed pairs', len(ren), 'conflicts', conflict)

const_bits = []
for lhs, rhs in pre.assigns:
    if len(lhs) != len(rhs):
        continue
    for a, b in zip(lhs, rhs):
        if b in ("1'b0", "1'b1"):
            const_bits.append((a, b[-1]))
mapped = [(ren.get(a, a), b) for a, b in const_bits]
rnames = set(rt.ports)
for n, (hi, lo) in rt.buses.items():
    for k in range(lo, hi + 1):
        rnames.add('%s[%d]' % (n, k))
    rnames.add(n)
bad = [a for a, _ in mapped if a not in rnames]
print('const', len(const_bits), 'unmatched after connection-based mapping:', len(bad))

def vsel(name):
    m = re.match(r'(.*)\[(\d+)\]$', name)
    if not m:
        return '\\' + name + ' '
    base, idx = m.group(1), m.group(2)
    if re.match(r'^[A-Za-z_][\w$]*$', base):
        return base + '[' + idx + ']'
    return '\\' + base + ' [' + idx + ']'

p = Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v')
txt = p.read_text()
marker = '  // restored constant tie-offs (dropped by the OpenROAD netlist round-trip)\n'
m = txt.find(marker)
if m >= 0:
    endm = txt.rfind('\nendmodule')
    txt = txt[:m] + txt[endm:]
lines = ['  assign %s = 1\'b%s;' % (vsel(a), b) for a, b in mapped]
i = txt.rfind('\nendmodule')
txt = txt[:i] + '\n' + marker + '\n'.join(lines) + '\n' + txt[i:]
p.write_text(txt)
print('rewrote', len(lines), 'assigns')
