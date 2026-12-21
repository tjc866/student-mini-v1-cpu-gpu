# -*- coding: utf-8 -*-
# Normalised connectivity diff: treat routed "name[0]" as pre's "name" (OpenROAD bit-blast naming).
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
a = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
b = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
ia = {name: (cell, pins) for cell, name, pins in a.instances}
ib = {name: (cell, pins) for cell, name, pins in b.instances}
def norm(nm):
    return nm
def norm_list(l):
    out = []
    for x in l:
        if x.endswith('][0]'):
            out.append(x[:-3])
        else:
            out.append(x)
    return out
diffs = 0
lost = 0
samples = []
for n in sorted(set(ia) & set(ib)):
    ca, pa = ia[n]
    cb, pb = ib[n]
    for p in pa:
        if p not in pb:
            samples.append(('missing pin', n[:50], p)); diffs += 1; continue
        la = pa[p]
        lb = norm_list(pb[p])
        if la != lb:
            diffs += 1
            if any(x.startswith('_NC') for x in pb[p]):
                lost += 1
            if len(samples) < 15:
                samples.append(('conn', n[:50], p, la[:3], pb[p][:3]))
print('differences (normalised):', diffs, 'with _NC:', lost)
for s in samples:
    print(s)
