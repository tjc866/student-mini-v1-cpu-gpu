# -*- coding: utf-8 -*-
n = 0
for l in open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L'):
        continue
    print(repr(l[:80]))
    n += 1
    if n >= 8:
        break
