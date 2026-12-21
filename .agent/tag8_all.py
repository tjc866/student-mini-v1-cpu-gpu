# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
for pat in ('mem_req_tag[8]', 'mem_req_tag [8]', 'mem_req_tag[0]', 'mem_req_tag[10]', 'TIE', 'LOGIC0', "1'h0"):
    ms = re.findall(r'[^\n]*' + re.escape(pat) + r'[^\n]*', txt)
    print('===', pat, len(ms))
    for h in ms[:3]:
        print('   ', h[:200])
