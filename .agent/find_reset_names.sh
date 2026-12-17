#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'EOF'
from pathlib import Path
names = {}
for line in open('gate/work/program-soc-orig/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]
import re
hits = [(n, i) for n, i in names.items() if re.search(r'reset|por', n, re.I)]
for n, i in hits[:30]:
    print(i, n)
EOF
