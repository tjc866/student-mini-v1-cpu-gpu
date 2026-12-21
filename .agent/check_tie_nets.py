# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
print("1'b0:", txt.count("1'b0"), "1'b1:", txt.count("1'b1"))
for pat in ('one_', 'zero_'):
    ms = re.findall(r'[^\n]*' + pat + r'[^\n]*', txt)
    print(pat, 'lines', len(ms))
    for h in ms[:4]:
        print('   ', h[:180])
