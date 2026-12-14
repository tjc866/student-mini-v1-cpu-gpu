#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
OR=$ROOT/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
LOG=$ROOT/gate/logs/openroad-ho.txt
cd "$OR/build" || exit 1

echo "=== 配置：header-only spdlog + 关 LTO $(date '+%T') ===" > "$LOG"
cmake -DSPDLOG_HEADER_ONLY=ON \
      -DCMAKE_CXX_FLAGS="-DSPDLOG_HEADER_ONLY -DSPDLOG_ACTIVE_LEVEL=0" \
      -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=OFF \
      -DCMAKE_EXE_LINKER_FLAGS="" . >> "$LOG" 2>&1
echo "cmake rc=$?" >> "$LOG"

echo "=== 全量重编 -j2 $(date '+%T') ===" >> "$LOG"
export LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:${LIBRARY_PATH:-}"
make -j2 openroad > "$ROOT/gate/logs/openroad-ho-raw.log" 2>&1
RC=$?
echo "make rc=$RC $(date '+%T')" >> "$LOG"

if [ -s "$OR/build/bin/openroad" ]; then
    echo "✅ openroad $(ls -lh "$OR/build/bin/openroad" | awk '{print $5}')" >> "$LOG"
    "$OR/build/bin/openroad" -version >> "$LOG" 2>&1
else
    echo "未生成" >> "$LOG"
    grep -E "undefined reference|error:" "$ROOT/gate/logs/openroad-ho-raw.log" | head -6 >> "$LOG"
fi
