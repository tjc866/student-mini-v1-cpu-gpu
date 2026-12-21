#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - <<'PY'
import re
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
s=Path(f'{ROOT}/gate/out-dbg7/window.saif').read_text()
for inst in ['_29932_','_29933_','_29934_','_29939_','_29940_']:
    m=re.search(r'\(INSTANCE '+inst+r'\b.*?\n(.*?)\n\)\n', s, re.S)
    if m:
        seg=m.group(1)
        tabs=re.findall(r'\((CLK|D|Q|RESET_B) \(T0 (\d+)\) \(T1 (\d+)\).*?\(TC (\d+)\)\)', seg)
        print(inst, tabs)
    else:
        print(inst, 'not found')
PY
