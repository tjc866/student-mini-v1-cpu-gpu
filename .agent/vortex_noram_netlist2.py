# -*- coding: utf-8 -*-
# Remove every VX_sp_ram_asic / VX_dp_ram_asic instance block (line-based, robust).
import re
SRC = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/syn/yosys/build_Vortex/out/Vortex_mapped.v'
DST = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_noram.v'
start = re.compile(r'^\s*\\?\$paramod\$[0-9a-f]+\\VX_(?:s|d)p_ram_asic\s+')
out = []
removed = 0
inblk = False
for line in open(SRC, errors='ignore'):
    if not inblk and start.match(line):
        inblk = True
        removed += 1
        continue
    if inblk:
        if line.rstrip().endswith(');'):
            inblk = False
        continue
    out.append(line)
print('removed', removed, 'blocks; lines left', len(out))
open(DST, 'w').writelines(out)
