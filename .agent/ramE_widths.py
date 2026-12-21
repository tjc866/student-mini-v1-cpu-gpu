# -*- coding: utf-8 -*-
import re
NET = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull.v'
txt = open(NET, errors='ignore').read()
i = txt.find('VX_RAM_E')
# find the instance block containing .wdata( with braces for E (after i)
j = txt.find('VX_RAM_E', i + 1) if txt.find('VX_RAM_E', i + 1) > 0 else i
blk = txt[i:txt.find(');', i) + 2]
for pin in ('wdata', 'wren', 'waddr', 'raddr', 'rdata'):
    m = re.search(r'\.%s\((.*?)\)' % pin, blk, re.S)
    s = m.group(1) if m else ''
    ranges = re.findall(r'\[(\d+):(\d+)\]', s)
    bits = sum(abs(int(a) - int(b)) + 1 for a, b in ranges)
    print(pin, 'slices', ranges, 'bits', bits, 'net' if '\\' in s and not ranges else '', s[:60].replace('\n', ' '))
