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
lines=nl.splitlines()
# 找每个 sh_q[0][b] 的 Q 触发器实例
qinst={}
for i,l in enumerate(lines):
    m=re.search(r'\.Q\(\\u_q511\.sh_q\[0\] \[(\d+)\]\)\)', l)
    if m:
        for j in range(i,-1,-1):
            mm=re.search(r'sky130_fd_sc_hd__dfrtp_1 (_\d+_) ', lines[j])
            if mm:
                qinst[int(m.group(1))]=mm.group(1); break
print('sh_q[0] flops:', {k:qinst.get(k) for k in range(9)})
for b in range(9):
    ins=qinst.get(b)
    if ins:
        p=pin2net.get(ins,{})
        print(b, ins, 'Dnet', p.get('D'), 'Qnet', p.get('Q'), 'CLK', p.get('CLK'))
# shift_s0 bits: find driver output net
def shift_net(b):
    pat=re.compile(r'\.(\w+)\(\\u_q511\.shift_s0 \['+str(b)+r'\]\)')
    for i,l in enumerate(lines):
        if pat.search(l):
            for j in range(i, max(-1,i-12), -1):
                mm=re.search(r'sky130_fd_sc_hd__\w+ (_\d+_) ', lines[j])
                if mm:
                    pin=pat.search(l).group(1)
                    return pin2net.get(mm.group(1),{}).get(pin)
    return None
print('shift_s0 nets:', {b: shift_net(b) for b in range(9)})
PY
