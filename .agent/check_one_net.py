# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
for pat in (r'\bone_\b', r'\bzero_\b'):
    ms = re.findall(r'[^\n]*' + pat + r'[^\n]*', txt)
    print(pat, 'lines', len(ms))
    for h in ms[:6]:
        print('   ', h[:200])
