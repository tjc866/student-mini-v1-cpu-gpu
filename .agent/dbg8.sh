#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - <<'PY'
import re, subprocess, os
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
prog=Path(f'{ROOT}/gate/unit-program-pipei/program.txt').read_text().splitlines()
Dnets=[690,10078,9365,9367,9368,9370,9372,9374,698]   # shift_s0[0..8]
Qnets=[18494,18497,18500,18503,18506,18509,18512,18515,18518]  # sh_q[0][0..8]
# 找 D 网 -> iq 状态网
d2iq={}
for line in prog:
    if line.startswith('F '):
        p=line.split()
        clk,pol,iq=p[1],p[2],p[3]
        n=int(p[4]); ins=p[5:5+n]; tt=p[5+n]
        if n==1 and int(ins[0]) in Dnets:
            d2iq[int(ins[0])]=int(iq)
print('D->state:', d2iq)
# 找 Q 网 -> 驱动器 的输入
q_to_in={}
for line in prog:
    if line.startswith('C '):
        p=line.split()
        out=int(p[1]); n=int(p[3]); ins=[int(x) for x in p[4:4+n]]
        if out in Qnets and n==1:
            q_to_in[out]=ins[0]
print('Q->in:', q_to_in)
nets=','.join(str(x) for x in list(d2iq.values())+Qnets+list(q_to_in.values()))
print('nets:', nets)
env=dict(os.environ); env['GS_DUMP_FROM']='7307'; env['GS_DUMP_TO']='7307'; env['GS_DUMP_NETS']=nets
os.makedirs(f'{ROOT}/gate/out-dbg8', exist_ok=True)
r=subprocess.run([f'{ROOT}/gate/work/gatesim', f'{ROOT}/gate/unit-program-pipei/program.txt',
  f'{ROOT}/gate/unit-program-pipei/saifmap.txt', f'{ROOT}/gate/vecmmio_pipe2.trace',
  f'{ROOT}/gate/out-dbg8'], capture_output=True, text=True, env=env, timeout=600)
for line in (r.stderr+r.stdout).splitlines():
    if line.startswith('DUMP'):
        print(line)
PY
