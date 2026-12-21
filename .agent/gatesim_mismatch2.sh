#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-mm2; mkdir -p out-mm2
"$ROOT/gate/work/gatesim" "$ROOT/gate/unit-program-pipe5syn/program.txt" \
    "$ROOT/gate/unit-program-pipe5syn/saifmap.txt" "$ROOT/gate/vecmmio_pipe2.trace" \
    "$ROOT/gate/out-mm2" --mismatch-log 200000 > /dev/null 2>&1
wc -l "$ROOT/gate/out-mm2/mismatch.log"
python3 - <<'PY'
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
# 从 trace 里得到 ack 周期（bit0），以及 ack=1 且 dat_o 有效的周期
ack=set(); ack_valid={}
cur=None
for line in Path(f'{ROOT}/gate/vecmmio_pipe2.trace').read_text().splitlines():
    if line.startswith('O '):
        _, cyc, h = line.split()
        v=int(h,16); cyc=int(cyc)
        ackb = v & 1
        if ackb: ack.add(cyc)
        ack_valid[cyc]=v
ml=[]
for line in Path(f'{ROOT}/gate/out-mm2/mismatch.log').read_text().splitlines():
    p=line.split()
    ml.append(int(p[0]))
print('mismatch cycles:', len(ml))
in_ack=[c for c in ml if c in ack]
print('mismatch at ack cycles:', len(in_ack))
print('first ack cycles:', sorted(ack)[:6])
print('first mismatch cycles:', ml[:6])
# 看 mismatch 是否在 ack 之前（等待期）
print('sample mismatch lines:', [l for l in Path(f'{ROOT}/gate/out-mm2/mismatch.log').read_text().splitlines()[:3]])
# 每个 ack 周期是否都在 mismatch 里
print('ack total:', len(ack), 'ack mismatched:', len([c for c in ack if c in set(ml)]))
PY
