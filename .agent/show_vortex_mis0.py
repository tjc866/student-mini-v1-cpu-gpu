# -*- coding: utf-8 -*-
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/out-vortex0/mismatch.log'
for i, l in enumerate(open(p)):
    print(l.rstrip()[:300])
    if i >= 8:
        break
