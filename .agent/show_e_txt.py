# -*- coding: utf-8 -*-
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
i = txt.find('VX_RAM_E')
j = txt.find(');', i)
print(txt[i:j + 3][:3000])
