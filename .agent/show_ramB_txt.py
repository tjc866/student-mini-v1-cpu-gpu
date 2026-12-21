# -*- coding: utf-8 -*-
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v', errors='ignore').read()
i = txt.find('gpr_ram.g_asic.dp_ram_asic')
print('idx', i)
print(txt[i - 200:i + 3000])
