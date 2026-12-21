# -*- coding: utf-8 -*-
for i, l in enumerate(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/out-vortex/mismatch.log')):
    print(l.rstrip()[:300])
    if i >= 25:
        break
