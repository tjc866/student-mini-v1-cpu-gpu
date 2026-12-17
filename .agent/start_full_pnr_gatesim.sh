#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
# stop the synth-netlist full run
pkill -f 'gatesim.*program-soc-orig2' 2>/dev/null
sleep 2
cd "$ROOT/gate" || exit 1
rm -rf out-full-pnr && mkdir -p out-full-pnr
nohup setsid timeout -k 10 72000 "$ROOT/gate/work/gatesim" \
  "$ROOT/gate/work/program-soc-pnr/program.txt" \
  "$ROOT/gate/work/program-soc-pnr/saifmap.txt" \
  "$ROOT/gate/soc/soc_trace.txt" out-full-pnr --mismatch-log 20 \
  > "$ROOT/gate/logs/gatesim-full-pnr.log" 2>&1 < /dev/null &
sleep 3
pgrep -af 'gatesim.*program-soc-pnr' | head -3
date '+%T'
