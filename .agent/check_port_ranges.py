# -*- coding: utf-8 -*-
import re
for f in ('vortex_ramfull.v', 'vortex_ramfull_routed_fix.v'):
    txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/' + f, errors='ignore').read()
    print('=====', f)
    for p in ('mem_req_valid', 'mem_req_rw', 'mem_req_byteen', 'mem_req_addr', 'mem_req_data', 'mem_req_tag',
              'mem_req_ready', 'mem_rsp_valid', 'mem_rsp_data', 'mem_rsp_tag', 'mem_rsp_ready'):
        m = re.search(r'\n\s*(input|output)\s*(\[[^\]]*\])?\s*' + p + r'\s*;', txt)
        print('%-16s %s' % (p, (m.group(0).strip() if m else '??')))
