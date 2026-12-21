# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
cnt = 0
for l in open(ROOT + 'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L') or l.startswith('E') or not l.strip():
        continue
    t = l.split()
    if t[0] != 'I':
        continue
    v = int(t[2], 16)
    if v & 1:
        print('start=1 at cycle', t[1])
        cnt += 1
        if cnt > 10:
            break
print('total start=1 events (capped):', cnt)
