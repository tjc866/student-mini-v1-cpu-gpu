#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
python3 - <<'EOF'
from pathlib import Path
i_cycles, o_cycles = [], []
nI = nO = 0
last = 0
for line in open('gate/soc/soc_trace.txt'):
    t = line.split()
    if not t: continue
    if t[0] == 'I':
        nI += 1; i_cycles.append(int(t[1]))
    elif t[0] == 'O':
        nO += 1; o_cycles.append(int(t[1]))
    elif t[0] == 'E':
        print('E =', t[1])
    if t[0] in ('I', 'O'):
        last = int(t[1])
print('I lines', nI, 'O lines', nO)
print('last event cycle', last)
print('I cycle range', min(i_cycles), max(i_cycles))
print('O cycle range', min(o_cycles), max(o_cycles))
print('edge->cycle (2 edges/cycle): last =', last / 2)
EOF
