#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-vortex
rm -f out-vortex/*
nohup ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  logs/vortex-nano-trace.txt out-vortex --mismatch-log 20 \
  --ckpt out-vortex/ckpt.bin --ckpt-every 500000 \
  > logs/gatesim-vortex-nano.log 2>&1 &
echo "started pid $!"
sleep 60
tail -3 logs/gatesim-vortex-nano.log
ls out-vortex/
