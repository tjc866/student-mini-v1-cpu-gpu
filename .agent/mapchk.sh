#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - <<'PY'
import re
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
nl=Path(f'{ROOT}/gate/unit/w8a8_mmio_pipe5.v').read_text()
sm=Path(f'{ROOT}/gate/unit-program-pipe5syn/saifmap.txt').read_text().splitlines()
qnet={}; inst=None
for line in sm:
    m=re.match(r'^I (_\d+_)', line)
    if m: inst=m.group(1); continue
    m=re.match(r'^P Q (\d+)', line)
    if m and inst: qnet[inst]=m.group(1)
lines=nl.splitlines()
def findq(sig):
    pat=re.compile(r'^\s*\.Q\('+re.escape(sig)+r'\)\s*,')
    for i,l in enumerate(lines):
        if pat.match(l):
            for j in range(i, max(-1,i-8), -1):
                mm=re.search(r'sky130_fd_sc_hd__\w+ (_\d+_) ', lines[j])
                if mm: return mm.group(1)
    return None
for b in range(9):
    sig=f'\\u_q511.sh_q[0] [{b}]'
    ins=findq(sig)
    print(b, ins, qnet.get(ins) if ins else None)
PY
