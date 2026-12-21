# -*- coding: utf-8 -*-
import re
for name in ('vortex_ramfull.v', 'vortex_ramfull_routed_fix.v'):
    txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/' + name, errors='ignore').read()
    print('=====', name)
    for m in list(re.finditer(r'[^\n]*mem_req_tag\[8\][^\n]*', txt))[:6]:
        print(m.group(0)[:300])
