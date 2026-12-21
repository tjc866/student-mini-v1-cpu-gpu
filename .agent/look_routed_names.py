# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
# find declarations / references with dat_in in the dcache bank 0 path
for m in list(re.finditer(r'[^\n]*g_banks\[0\]\.bank\.dat_in[^\n]*', txt))[:8]:
    print(m.group(0)[:240])
print('----')
for m in list(re.finditer(r'[^\n]*g_banks\[0\]\.bank\.reg_s0\.data_out[^\n]*', txt))[:5]:
    print(m.group(0)[:240])
