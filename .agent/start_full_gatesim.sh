#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-full && mkdir -p out-full
nohup setsid timeout -k 10 72000 "$ROOT/gate/work/gatesim" \
  "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" \
  "$ROOT/gate/soc/soc_trace.txt" out-full --mismatch-log 20 \
  > "$ROOT/gate/logs/gatesim-full.log" 2>&1 < /dev/null &
sleep 3
echo "started pid:"; pgrep -af 'gatesim.*soc_trace.txt' | head -3
date '+%T'
