# -*- coding: utf-8 -*-
# Show one instance block per VX_RAM_* type in the renamed netlist (pins + connected net text).
import re
NET = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull.v'
lines = open(NET, errors='ignore').read().splitlines()
for i, l in enumerate(lines):
    if re.match(r'^\s*VX_RAM_[A-E]\s', l):
        print('LINE', i + 1, l.strip()[:120])
        for j in range(i + 1, min(i + 14, len(lines))):
            print('   ', lines[j].strip()[:200])
            if lines[j].rstrip().endswith(');'):
                break
        print()
        if i > 3700000:
            break
