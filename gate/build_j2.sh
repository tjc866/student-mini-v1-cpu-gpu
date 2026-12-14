#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
OR=$ROOT/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
cd "$OR/build" || exit 1
export LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:/lib/x86_64-linux-gnu:${LIBRARY_PATH:-}"
LOG=$ROOT/gate/logs/openroad-j2.txt
echo "=== make -j2 openroad 开始 $(date '+%F %T') ===" > "$LOG"
make -j2 openroad > "$ROOT/gate/logs/openroad-j2-raw.log" 2>&1
echo "make rc=$? $(date '+%F %T')" >> "$LOG"
if [ -s "$OR/build/bin/openroad" ]; then
  echo "✅ openroad $(ls -lh "$OR/build/bin/openroad" | awk '{print $5}')" >> "$LOG"
  "$OR/build/bin/openroad" -version >> "$LOG" 2>&1
else
  echo "未生成" >> "$LOG"
  grep -E "error:|Killed|Terminated" "$ROOT/gate/logs/openroad-j2-raw.log" | tail -5 >> "$LOG"
fi
