# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
r = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
ninst = 0
npins = 0
nbits = 0
samples = []
for cell, inst, pins in r.instances:
    hit = False
    for p, bits in pins.items():
        bad = [b for b in bits if b.startswith('_NC')]
        if bad:
            npins += 1
            nbits += len(bad)
            hit = True
            if len(samples) < 10:
                samples.append((cell, inst[:60], p, bits[:4]))
    if hit:
        ninst += 1
print('instances with _NC:', ninst, 'pins:', npins, 'bits:', nbits)
for s in samples:
    print(s)
