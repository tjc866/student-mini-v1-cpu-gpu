# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
hits = re.findall(r'[^\n]*_NC[0-9]+[^\n]*', txt)
print('lines with _NC:', len(hits))
for h in hits[:12]:
    print(h[:200])
# how many distinct _NC nets
print('distinct', len(set(re.findall(r'_NC\d+', txt))))
