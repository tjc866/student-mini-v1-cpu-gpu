# -*- coding: utf-8 -*-
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/vortex-nano-trace.txt'
n = 0
for i, l in enumerate(open(p)):
    if l.startswith('L'):
        continue
    print(l.rstrip()[:200])
    n += 1
    if n > 12:
        break
