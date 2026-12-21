# -*- coding: utf-8 -*-
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v', errors='ignore').read()
i = txt.find('gpr_ram.g_asic.dp_ram_asic')
j = txt.find('.waddr(', i)
print(txt[j:j + 1600])
