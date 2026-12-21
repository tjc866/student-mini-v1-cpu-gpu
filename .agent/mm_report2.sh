#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
# 复制一份（避免 watcher 里 330 重跑时的写竞争）
cp -f out-mm2/mismatch.log out-mm2/mismatch-snap.log 2>/dev/null || true
wc -l out-mm2/mismatch-snap.log 2>/dev/null || true
python3 - <<'PY' | tee "$ROOT/gate/logs/mm-analysis.txt"
from pathlib import Path
from collections import Counter
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
outs={}
for line in Path(f'{ROOT}/gate/vecmmio_pipe2.trace').read_text().splitlines():
    if line.startswith('O '):
        parts = line.split()
        if len(parts) == 3:
            outs[int(parts[1])] = int(parts[2],16)
nm=[f'dat_o[{31-i}]' for i in range(32)] + ['ack_o']
ml=[]
for line in Path(f'{ROOT}/gate/out-mm2/mismatch-snap.log').read_text().splitlines():
    p=line.split()
    if not p: continue
    cyc=int(p[0]); bits=[]
    for t in p[1:]:
        q=t.split(':')
        if len(q)!=2: continue
        bits.append((int(q[0]),int(q[1])))
    ml.append((cyc,bits))
acks=set(c for c,v in outs.items() if v & 1)
ackml=[(c,b) for c,b in ml if c in acks]
print('mismatch cycles', len(ml), 'ack total', len(acks), 'ack-mismatched', len(ackml))
for c,b in ackml[:6]:
    v=outs[c]; dat=v>>1; ac=v&1
    print(' ack cycle',c,'RTL dat_o=%08x'%dat,'ack',ac,'bits:',[nm[i]+':exp'+str(e) for i,e in b][:6])
cnt=Counter()
for c,b in ml:
    for i,e in b: cnt[nm[i]]+=1
print('bit histogram:', cnt.most_common(8))
combos=Counter(tuple(nm[i] for i,e in b) for c,b in ackml[:3000])
print('ack-mismatch bit combos:', combos.most_common(5))
PY
