#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - "$@" <<'PY'
import re, subprocess, os, sys
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
cycle = sys.argv[1] if len(sys.argv)>1 else '7307'
specs = sys.argv[2:] if len(sys.argv)>2 else ['scale_q']
nl=Path(f'{ROOT}/gate/pnr/unit_pipe5i.v').read_text()
sm=Path(f'{ROOT}/gate/unit-program-pipei/saifmap.txt').read_text().splitlines()
pin2net={}; inst=None
for line in sm:
    m=re.match(r'^I (_\d+_)', line)
    if m: inst=m.group(1); pin2net[inst]={}; continue
    m=re.match(r'^P (\S+) (\d+)', line)
    if m and inst: pin2net[inst][m.group(1)]=m.group(2)
lines=nl.splitlines()
def find_inst(expr):
    # 找驱动该 net 的单元：行里出现 .PIN(expr 且该行或往前有实例名
    pat=re.compile(r'\.(\w+)\('+re.escape(expr)+r'\)')
    for i,l in enumerate(lines):
        pm=pat.search(l)
        if not pm: continue
        pin=pm.group(1)
        ins=None
        for j in range(i, max(-1,i-12), -1):
            mm=re.search(r'sky130_fd_sc_hd__\w+ (_\d+_) ', lines[j])
            if mm: ins=mm.group(1); break
        if ins: return ins, pin
    return None, None
def net_index(expr):
    ins,pin=find_inst(expr)
    if not ins: return None
    return pin2net.get(ins,{}).get(pin)
sigs=[]; got={}
for sp in specs:
    nb=0
    for b in range(0,64):
        cands = [f'{sp} [{b}]', f'{sp}[{b}]']
        idx=None
        for c in cands:
            idx=net_index(c)
            if idx: 
                sigs.append((f'{sp}[{b}]', idx)); nb+=1; break
        if not idx: break
    got[sp]=nb
print('bits', got)
if sigs:
    env=dict(os.environ); env['GS_DUMP_CYCLE']=cycle; env['GS_DUMP_NETS']=','.join(v for _,v in sigs)
    os.makedirs(f'{ROOT}/gate/out-dbg6', exist_ok=True)
    r=subprocess.run([f'{ROOT}/gate/work/gatesim', f'{ROOT}/gate/unit-program-pipei/program.txt',
      f'{ROOT}/gate/unit-program-pipei/saifmap.txt', f'{ROOT}/gate/vecmmio_pipe2.trace',
      f'{ROOT}/gate/out-dbg6'], capture_output=True, text=True, env=env, timeout=600)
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
