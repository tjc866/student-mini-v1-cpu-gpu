# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull.v', errors='ignore').read()
pat = re.compile(r'[^\n]*mem_req_tag[^\n]*')
hits = pat.findall(txt)
print('hits', len(hits))
for h in hits[:10]:
    print(h[:300])
print('---- tag[8] lines ----')
for h in hits:
    if 'mem_req_tag[8]' in h or 'mem_req_tag [8]' in h:
        print(h[:400])
