#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-nano && mkdir -p out-nano
./work/gatesim2 \
  work/program-nano/program.txt \
  work/program-nano/saifmap.txt \
  soc/soc_trace_nano.txt \
  out-nano \
  --mismatch-log 20 \
  --ckpt out-nano/ckpt.bin \
  --ckpt-every 500000 > "$ROOT/gate/logs/gatesim-nano.log" 2>&1
echo "gatesim rc=$?" >> "$ROOT/gate/logs/gatesim-nano.log"
