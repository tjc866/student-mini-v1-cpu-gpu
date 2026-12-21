#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
g++ -O2 -std=c++17 -o gate/work/gatesim sources/tools/gatesim/gatesim.cpp 2>&1 | tail -3
python3 - <<'PY'
import re, subprocess, os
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
def net_index(expr):
    pat=re.compile(r'\.(\w+)\('+re.escape(expr)+r'\)')
    for i,l in enumerate(lines):
        pm=pat.search(l)
        if not pm: continue
        ins=None
        for j in range(i, max(-1,i-12), -1):
            mm=re.search(r'sky130_fd_sc_hd__\w+ (_\d+_) ', lines[j])
            if mm: ins=mm.group(1); break
        if ins:
            return pin2net.get(ins,{}).get(pm.group(1))
    return None
def bits_of(sig):
    out=[]
    for b in range(64):
        for c in (f'{sig} [{b}]', f'{sig}[{b}]'):
            idx=net_index(c)
            if idx: out.append((f'{sig}[{b}]', idx)); break
        else: break
    return out
sigs=[]
for s in ('\\u_q511.shift_s0','\\u_q511.sh_q[0]','\\u_q511.sh_q[1]','scale_q'):
    sigs += bits_of(s)
print('bits found', len(sigs))
env=dict(os.environ); env['GS_DUMP_FROM']='7284'; env['GS_DUMP_TO']='7310'
env['GS_DUMP_NETS']=','.join(v for _,v in sigs)
os.makedirs(f'{ROOT}/gate/out-dbg7', exist_ok=True)
r=subprocess.run([f'{ROOT}/gate/work/gatesim', f'{ROOT}/gate/unit-program-pipei/program.txt',
  f'{ROOT}/gate/unit-program-pipei/saifmap.txt', f'{ROOT}/gate/vecmmio_pipe2.trace',
  f'{ROOT}/gate/out-dbg7'], capture_output=True, text=True, env=env, timeout=900)
name_of={v:n for n,v in sigs}
for line in (r.stderr+r.stdout).splitlines():
    if not line.startswith('DUMP'): continue
    parts=line.split()
    vals=dict(p.split('=') for p in parts[2:])
    groups={}
    for k,v in vals.items():
        n=name_of.get(k)
        if not n: continue
        nm,bit=n.rsplit('[',1); bit=int(bit[:-1])
        groups.setdefault(nm,{})[bit]=int(v)
    row={}
    for nm,d in groups.items(): row[nm]=sum(v<<b for b,v in d.items())
    print(parts[1], ' '.join(f'{k}=0x{v:x}' for k,v in row.items()))
PY
