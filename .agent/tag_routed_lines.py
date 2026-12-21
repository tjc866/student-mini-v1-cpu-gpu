# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
hits = re.findall(r'[^\n]*mem_req_tag[^\n]*', txt)
print('hits', len(hits))
for h in hits[:12]:
    print(h[:240])
