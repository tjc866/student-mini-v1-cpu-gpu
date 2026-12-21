# -*- coding: utf-8 -*-
# Compare the pre-route (vortex_ramfull.v) and routed (vortex_ramfull_routed_fix.v) netlist connectivity
# per (instance, pin). Reports how many connections differ (lost / changed by the OpenROAD round-trip).
import sys
from collections import Counter
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
a = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
b = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
print('instances pre', len(a.instances), 'routed', len(b.instances))
ia = {name: (cell, pins) for cell, name, pins in a.instances}
ib = {name: (cell, pins) for cell, name, pins in b.instances}
print('only pre', len(set(ia) - set(ib)), 'only routed', len(set(ib) - set(ia)))
common = sorted(set(ia) & set(ib))
diff = 0
samples = []
for n in common:
    ca, pa = ia[n]
    cb, pb = ib[n]
    if ca != cb:
        samples.append(('celltype', n[:80], ca, cb)); diff += 1; continue
    if set(pa) != set(pb):
        samples.append(('pins', n[:80], len(pa), len(pb))); diff += 1; continue
    for p in pa:
        if pa[p] != pb[p]:
            diff += 1
            if len(samples) < 20:
                samples.append(('conn', n[:70], p, pa[p][:4], pb[p][:4]))
            break
print('connections differing', diff)
for s in samples:
    print(s)
