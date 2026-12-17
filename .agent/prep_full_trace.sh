#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
# make sure the full trace ends with an E record
python3 - <<'EOF'
from pathlib import Path
p = Path('gate/soc/soc_trace.txt')
t = p.read_text()
if not t.rstrip().endswith(('',)) or not t.rstrip().splitlines()[-1].startswith('E '):
    lines = t.rstrip().splitlines()
    last = lines[-1].split()
    end = int(last[1]) + 1
    with p.open('a') as f:
        f.write(f'E {end}\n')
    print('appended E', end)
else:
    print('E already present')
EOF
ls -l gate/soc/soc_trace.txt | cut -c1-60
tail -2 gate/soc/soc_trace.txt
