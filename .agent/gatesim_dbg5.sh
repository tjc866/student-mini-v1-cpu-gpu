#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - "$@" <<'PY'
import re, subprocess, os, sys
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
cycle = sys.argv[1] if len(sys.argv)>1 else '7307'
names = sys.argv[2:] if len(sys.argv)>2 else ['sh_q[0]']
NETLIST=f'{ROOT}/gate/pnr/unit_pipe5i.v'
SMAP=f'{ROOT}/gate/unit-program-pipei/saifmap.txt'
PROG=f'{ROOT}/gate/unit-program-pipei/program.txt'
nl=Path(NETLIST).read_text()
sm=Path(SMAP).read_text().splitlines()
qnet={}; inst=None
for line in sm:
    m=re.match(r'^I (_\d+_)', line)
    if m: inst=m.group(1); continue
    m=re.match(r'^P Q (\d+)', line)
    if m and inst: qnet[inst]=m.group(1)
lines=nl.splitlines()
def findq(sig):
    pat=re.compile(r'^\s*\.Q\('+re.escape(sig)+r'\)\s*,?')
    for i,l in enumerate(lines):
        if pat.match(l):
            for j in range(i, max(-1,i-8), -1):
                mm=re.search(r'sky130_fd_sc_hd__\w+ (_\d+_) ', lines[j])
                if mm: return mm.group(1)
    return None
sigs=[]
for name in names:
    for b in range(0,128):
        sig=f'\\u_q511.{name} [{b}]'
        ins=findq(sig)
        if ins and ins in qnet:
            sigs.append((f'{name}[{b}]', qnet[ins]))
        else:
            break
print('found bits', len(sigs))
if sigs:
    env=dict(os.environ); env['GS_DUMP_CYCLE']=cycle; env['GS_DUMP_NETS']=','.join(v for _,v in sigs)
    os.makedirs(f'{ROOT}/gate/out-dbg5', exist_ok=True)
    r=subprocess.run([f'{ROOT}/gate/work/gatesim', PROG, SMAP, f'{ROOT}/gate/vecmmio_pipe2.trace',
      f'{ROOT}/gate/out-dbg5'], capture_output=True, text=True, env=env, timeout=600)
    name_of={v:n for n,v in sigs}
    for line in (r.stderr+r.stdout).splitlines():
        if line.startswith('DUMP'):
            vals=dict(p.split('=') for p in line.split()[2:])
            groups={}
            for k,v in vals.items():
                n=name_of.get(k)
                if not n: continue
                nm,bit=n.rsplit('[',1); bit=int(bit[:-1])
                groups.setdefault(nm,{})[bit]=int(v)
            for nm,d in groups.items():
                val=sum(v<<b for b,v in d.items())
                print(f'{nm} = 0x{val:x} ({val})')
            break
PY
