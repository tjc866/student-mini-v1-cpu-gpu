# -*- coding: utf-8 -*-
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/vortex-nano-porttrace.txt')
lines = p.read_text().splitlines()
print('lines', len(lines))
print('head:', lines[:6])
print('tail:', lines[-3:])
last = 0
nI = nO = 0
for l in lines:
    if l.startswith('L') or not l:
        continue
    t = l.split()
    cyc = int(t[1])
    last = max(last, cyc)
    if t[0] == 'I': nI += 1
    else: nO += 1
print('nI', nI, 'nO', nO, 'last cycle', last)
with open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/vortex-nano-trace.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
    f.write('E %d\n' % (last + 1))
print('wrote E', last + 1)
