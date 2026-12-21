# -*- coding: utf-8 -*-
import re
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v', errors='ignore').read()
# find every VX_RAM_ instance block and report pins whose connections mention _NC
insts = list(re.finditer(r'\n\s*(VX_RAM_[A-E])\s+\\?([^\s(]+)', txt))
print('ram instances', len(insts))
bad = {}
for m in insts:
    start = m.start()
    end = txt.find(');', start) + 2
    blk = txt[start:end]
    nc_pins = [p for p in ('clk', 'reset', 'read', 'write', 'wren', 'addr', 'raddr', 'waddr', 'wdata', 'rdata')
               if re.search(r'\.%s\([^)]*_NC' % p, blk, re.S)]
    if nc_pins:
        bad.setdefault(m.group(1), set()).update(nc_pins)
print('types with _NC pins:', {k: sorted(v) for k, v in bad.items()})
