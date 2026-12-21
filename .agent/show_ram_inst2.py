# -*- coding: utf-8 -*-
import re
NET = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull.v'
lines = open(NET, errors='ignore').read().splitlines()
seen = set()
for i, l in enumerate(lines):
    m = re.match(r'^\s*(VX_RAM_[A-E])\s', l)
    if m and m.group(1) not in seen:
        seen.add(m.group(1))
        print('TYPE', m.group(1), 'LINE', i + 1)
        for j in range(i + 1, min(i + 14, len(lines))):
            print('   ', lines[j].strip()[:220])
            if lines[j].rstrip().endswith(');'):
                break
        print()
