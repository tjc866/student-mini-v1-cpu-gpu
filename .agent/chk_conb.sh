#!/usr/bin/env bash
LIB=$(ls ~/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
python3 - "$LIB" <<'PY'
import sys, re
t = open(sys.argv[1], errors='ignore').read()
i = t.find('cell ("sky130_fd_sc_hd__conb_1")')
seg = t[i:i+3000]
for line in seg.splitlines():
    if 'pin (' in line or 'function' in line or 'direction' in line:
        print(line.strip()[:110])
PY
