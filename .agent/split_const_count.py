# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
m = txt.find('restored constant tie-offs')
pre_part, post_part = txt[:m], txt[m:]
for tag, part in (('before', pre_part), ('after', post_part)):
    n = len(re.findall(r"(?m)^\s*assign [^\n]*1'b[01];", part))
    print(tag, 'len', len(part), 'const assigns', n)
print('tail:', repr(txt[-300:]))
