# -*- coding: utf-8 -*-
# Append the E record to the zero-init Vortex port trace and print the first events.
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
src = ROOT / 'gate/logs/vortex-nano-porttrace0.txt'
dst = ROOT / 'gate/logs/vortex-nano-trace0.txt'
last = 0
n = 0
with open(src) as f, open(dst, 'w') as g:
    for l in f:
        if l.startswith('L') or not l.strip():
            g.write(l)
            continue
        t = l.split()
        if t[0] == 'E':
            continue
        last = max(last, int(t[1]))
        g.write(l)
        n += 1
    g.write('E %d\n' % (last + 1))
print('events', n, 'last', last, 'E', last + 1)
for i, l in enumerate(open(dst)):
    if l.startswith('L'):
        continue
    print(l.rstrip()[:160])
    if i > 6:
        break
