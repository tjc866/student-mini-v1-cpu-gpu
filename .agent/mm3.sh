#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-mm3; mkdir -p out-mm3
timeout 600 ./work/gatesim unit-program-pipe5syn/program.txt unit-program-pipe5syn/saifmap.txt vecmmio_pipe2.trace out-mm3 --mismatch-log 200000 > /dev/null 2>&1
echo "gatesim done rc=$?"
wc -l out-mm3/mismatch.log
python3 - <<'PY' | tee "$ROOT/gate/logs/mm-analysis3.txt"
from pathlib import Path
from collections import Counter
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
outs={}
for line in Path(f'{ROOT}/gate/vecmmio_pipe2.trace').read_text().splitlines():
    if line.startswith('O '):
        p=line.split()
        if len(p)==3: outs[int(p[1])]=int(p[2],16)
nm=[f'dat_o[{31-i}]' for i in range(32)]+['ack_o']
ml=[]
for line in Path(f'{ROOT}/gate/out-mm3/mismatch.log').read_text().splitlines():
    p=line.split()
    if not p: continue
    cyc=int(p[0]); bits=[]
    for t in p[1:]:
        q=t.split(':')
        if len(q)==2: bits.append((int(q[0]),int(q[1])))
    ml.append((cyc,bits))
acks=set(c for c,v in outs.items() if v & 1)
ackml=[(c,b) for c,b in ml if c in acks]
print('total mismatch',len(ml),'ack change-cycles',len(acks),'ack-mismatch',len(ackml))
notsent=[(c,b) for c,b in ackml if (outs[c]>>1)!=0x80000000]
print('ack mismatches with RTL dat_o != 0x80000000:', len(notsent))
for c,b in notsent[:5]:
    print('  cycle',c,'RTL dat_o=%08x'%(outs[c]>>1),'bits',[(nm[i],e) for i,e in b][:3])
for c,b in ackml[:3]:
    print('  ack cyc',c,'RTL dat_o=%08x'%(outs[c]>>1),'bits',[(nm[i],e) for i,e in b][:3])
PY
