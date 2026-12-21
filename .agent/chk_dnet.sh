#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - <<'PY'
import re
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
nl=Path(f'{ROOT}/gate/pnr/unit_pipe5i.v').read_text()
sm=Path(f'{ROOT}/gate/unit-program-pipei/saifmap.txt').read_text().splitlines()
pin2net={}; inst=None
for line in sm:
    m=re.match(r'^I (_\d+_)', line)
    if m: inst=m.group(1); pin2net[inst]={}; continue
    m=re.match(r'^P (\S+) (\d+)', line)
    if m and inst: pin2net[inst][m.group(1)]=m.group(2)
print('_29932_ pins:', pin2net.get('_29932_'))
# find the driver instance of shift_s0[0] in netlist
lines=nl.splitlines()
pat=re.compile(r'\.(\w+)\(\\u_q511\.shift_s0 \[0\]\)')
for i,l in enumerate(lines):
    if pat.search(l):
        print('line',i, l.strip()[:120])
        for j in range(i, max(-1,i-12), -1):
            m=re.search(r'sky130_fd_sc_hd__(\w+) (_\d+_) ', lines[j])
            if m:
                print('cell', m.group(1), m.group(2), 'pins:', pin2net.get(m.group(2)))
                break
        break
# also find the flop Q pin net
print('Q of _29932_ =', pin2net.get('_29932_',{}).get('Q'))
PY
