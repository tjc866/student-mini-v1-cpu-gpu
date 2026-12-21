# -*- coding: utf-8 -*-
import re
for name in ('vortex_ramfull.v', 'vortex_ramfull_routed.v', 'vortex_ramfull_routed_fix.v'):
    p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/' + name
    txt = open(p, errors='ignore').read()
    i = txt.find('tag_store.g_asic.dp_ram_asic')
    if i < 0:
        print(name, 'not found')
        continue
    j = txt.find(');', i)
    blk = txt[i:j]
    pins = re.findall(r'\.(\w+)\(', blk)
    print(name, 'pins:', pins)
    m = re.search(r'\.wren\((.*?)\)\s*,\s*\n\s*\.waddr', blk, re.S)
    print('   wren:', (m.group(1)[:200] if m else 'n/a'))
