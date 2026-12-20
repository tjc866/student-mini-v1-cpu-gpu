# -*- coding: utf-8 -*-
# Remove the 36 RAM blackbox instances from the mapped netlist (P&R feasibility probe:
# OpenROAD has no LEF for the parameterized VX_*_ram_asic cells).
import re
SRC = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/syn/yosys/build_Vortex/out/Vortex_mapped.v'
DST = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_noram.v'
txt = open(SRC, errors='ignore').read()
pat = re.compile(r'\n  \\?\$paramod\$[0-9a-f]+\\VX_(?:s|d)p_ram_asic\s+\\?[^\s(]+\s*\(.*?\);\n', re.S)
new, n = pat.subn('\n', txt)
print('removed', n, 'instances; size', len(txt), '->', len(new))
open(DST, 'w').write(new)
