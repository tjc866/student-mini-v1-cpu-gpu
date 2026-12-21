# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
for l in open(ROOT + 'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L') or l.startswith('E') or not l.strip():
        continue
    t = l.split(); k = int(t[1])
    if 1786 <= k <= 1796:
        print(t[0], k, t[2][:60], '...', t[2][-40:])
