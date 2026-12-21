# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/syn/yosys/build_Vortex/out/Vortex_mapped.v', errors='ignore').read()
# print every line mentioning mem_req_valid (the port itself)
for m in list(re.finditer(r'[^\n]*mem_req_valid[^\n]*', txt))[:20]:
    print(m.group(0)[:200])
