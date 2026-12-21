#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-vortex0
rm -f out-vortex0/*
time ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  logs/vortex-nano-trace0.txt out-vortex0 --mismatch-log 20 \
  --ckpt out-vortex0/ckpt.bin --ckpt-every 1000000 > logs/gatesim-vortex-nano0.log 2>&1
echo "rc=$?"
tail -2 logs/gatesim-vortex-nano0.log
python3 - <<'PY'
import json
d = json.load(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/out-vortex0/gatesim.json'))
print({k: d[k] for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle','races','nets','elements','flops','macros')})
print('first bits:', d['first_mismatch_bits'][:200])
PY
