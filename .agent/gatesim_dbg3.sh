#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - <<'PY'
import re, subprocess, os
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
nl=Path(f'{ROOT}/gate/unit/w8a8_mmio_pipe5.v').read_text()
sm=Path(f'{ROOT}/gate/unit-program-pipe5syn/saifmap.txt').read_text().splitlines()
# instance -> Q net
qnet={}
inst=None
for line in sm:
    m=re.match(r'^I (_\d+_)', line)
    if m: inst=m.group(1); continue
    m=re.match(r'^P Q (\d+)', line)
    if m and inst: qnet[inst]=m.group(1)
# Q net name -> instance
def findq(sig):
    # netlist line like: .Q(\u_q511.t1_q[4] [0]),
    esc=sig.replace('\\','\\\\')
    pat=re.compile(r'^\s*\.Q\('+re.escape(sig)+r'\)\s*,')
    lines=nl.splitlines()
    for i,l in enumerate(lines):
        if pat.match(l):
            for j in range(i, max(-1,i-8), -1):
                mm=re.search(r'sky130_fd_sc_hd__\w+ (_\d+_) ', lines[j])
                if mm: return mm.group(1)
    return None
sigs=[]
for name,base in [('t1_q[4]',0),('shf_q[5]',0),('q16_q[6]',0),('res_q[8]',0),('prod_q[3]',0),('pp0_q[1]',0),('s01_q[2]',0)]:
    for b in range(0,16):
        sig=f'\\u_q511.{name} [{b}]'
        ins=findq(sig)
        if ins and ins in qnet:
            sigs.append((f'{name}[{b}]', qnet[ins]))
print('found', len(sigs))
nets=','.join(v for _,v in sigs)
env=dict(os.environ); env['GS_DUMP_CYCLE']='7307'; env['GS_DUMP_NETS']=nets
os.makedirs(f'{ROOT}/gate/out-dbg3', exist_ok=True)
r=subprocess.run([f'{ROOT}/gate/work/gatesim', f'{ROOT}/gate/unit-program-pipe5syn/program.txt',
  f'{ROOT}/gate/unit-program-pipe5syn/saifmap.txt', f'{ROOT}/gate/vecmmio_pipe2.trace',
  f'{ROOT}/gate/out-dbg3'], capture_output=True, text=True, env=env, timeout=600)
for line in (r.stderr+r.stdout).splitlines():
    if line.startswith('DUMP'):
        parts=line.split()
        vals=dict(p.split('=') for p in parts[2:])
        # 映射回名字
        name_of={v:n for n,v in sigs}
        groups={}
        for k,v in vals.items():
            n=name_of.get(k,k)
            nm=n.rsplit('[',1)[0]; bit=int(n.rsplit('[',1)[1][:-1])
            groups.setdefault(nm,{})[bit]=int(v)
        for nm,d in groups.items():
            val=sum(v<<b for b,v in d.items())
            print(f'{nm} = 0x{val:04x}  bits={d}')
        break
PY
