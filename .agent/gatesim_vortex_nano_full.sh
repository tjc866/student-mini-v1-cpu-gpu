#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-vortex
rm -f out-vortex/*
time ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  logs/vortex-nano-trace0.txt out-vortex --mismatch-log 20 \
  --qualify "$ROOT/.agent/vortex_qualify.txt" \
  --ckpt out-vortex/ckpt.bin --ckpt-every 1000000 > logs/gatesim-vortex-nano.log 2>&1
echo "rc=$?"
tail -2 logs/gatesim-vortex-nano.log
python3 - <<'PY'
import json
d = json.load(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/out-vortex/gatesim.json'))
print({k: d[k] for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle','races','nets','elements','flops','macros')})
print('first bits:', d['first_mismatch_bits'][:160])
PY
