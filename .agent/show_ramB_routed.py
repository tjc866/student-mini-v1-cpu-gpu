# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
nl = g.parse_netlist(Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v'), 'Vortex')
for cell, inst, pins in nl.instances:
    if cell.startswith('VX_RAM_B'):
        print(cell, inst[-60:], {p: len(v) for p, v in pins.items()})
        print('  waddr bits:', pins.get('waddr'))
        break
txt = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v', errors='ignore').read()
i = txt.find('gpr_ram.g_asic.dp_ram_asic')
blk = txt[i - 100:i + 4000]
j = blk.find('.waddr')
print('---waddr source---')
print(blk[j:j + 800])
