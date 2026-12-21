# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
ms = re.findall(r'[^\n]*1\'b[01][^\n]*', txt)
for h in ms[:10]:
    print(h[:200])
print('...', len(ms))
