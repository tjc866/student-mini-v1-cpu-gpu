# -*- coding: utf-8 -*-
import re
NET = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v'
lines = open(NET, errors='ignore').read().splitlines()
for i, l in enumerate(lines):
    if re.match(r'^\s*VX_RAM_A\s', l):
        print('LINE', i + 1, l.strip()[:100])
        for j in range(i + 1, min(i + 30, len(lines))):
            print('   ', lines[j].strip()[:260])
            if lines[j].rstrip().endswith(');'):
                break
        break
