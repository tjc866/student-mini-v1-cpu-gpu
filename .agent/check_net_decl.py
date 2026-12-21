# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v', errors='ignore').read()
for pat in ['commit_arb_if[0].data ;', 'fill_data ;', 'data_addr ;', 'allocate_addr ;']:
    print('===', pat)
    for m in list(re.finditer(r'^\s*wire [^\n]*' + re.escape(pat), txt, re.M))[:3]:
        print('   ', m.group(0)[:200])
# check declaration for one bit used in another RAM instance port
m = re.search(r'^\s*wire [^\n]*commit_arb_if\[0\]\.data ', txt, re.M)
print('decl:', m.group(0)[:200] if m else None)
