#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
# kill the 20h-timeout run, restart with 60h timeout (110M cycles @1270 cyc/s ~ 24h)
pkill -f 'gatesim.*program-soc-pnr' 2>/dev/null
sleep 2
cd "$ROOT/gate" || exit 1
rm -rf out-full-pnr && mkdir -p out-full-pnr
nohup setsid timeout -k 10 216000 "$ROOT/gate/work/gatesim" \
  "$ROOT/gate/work/program-soc-pnr/program.txt" \
  "$ROOT/gate/work/program-soc-pnr/saifmap.txt" \
  "$ROOT/gate/soc/soc_trace.txt" out-full-pnr --mismatch-log 20 \
  > "$ROOT/gate/logs/gatesim-full-pnr.log" 2>&1 < /dev/null &
sleep 3
pgrep -af 'gatesim.*program-soc-pnr' | head -3
date '+%T'
