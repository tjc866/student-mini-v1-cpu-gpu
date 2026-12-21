# -*- coding: utf-8 -*-
import re
pre = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull.v', errors='ignore').read()
routed = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
print('pre 1\'h0:', pre.count("1'h0"), "1'h1:", pre.count("1'h1"))
print('routed 1\'h0:', routed.count("1'h0"), "1'h1:", routed.count("1'h1"))
for l in re.findall(r'[^\n]*1\'h[01][^\n]*', pre)[:8]:
    print('PRE ', l[:200])
# how many assign statements in pre contain a constant
const_assigns = [l for l in re.findall(r'(?m)^\s*assign[^\n]*$', pre) if "1'h" in l]
print('assign lines with constants:', len(const_assigns))
