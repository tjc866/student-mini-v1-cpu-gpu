#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-opt && mkdir -p out-opt
./work/gatesim2 \
  work/program-opt/program.txt \
  work/program-opt/saifmap.txt \
  soc/soc_trace_opt.txt \
  out-opt \
  --mismatch-log 20 \
  --ckpt out-opt/ckpt.bin \
  --ckpt-every 500000 > "$ROOT/gate/logs/gatesim-opt.log" 2>&1
echo "gatesim rc=$?" >> "$ROOT/gate/logs/gatesim-opt.log"
