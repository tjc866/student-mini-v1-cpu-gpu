#!/usr/bin/env bash
# 直接从 WSL 启动 P&R（不经过队列），看它能否存活。
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
OR=$ROOT/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad
export LD_LIBRARY_PATH="$HOME/tools/spdlog115/lib:${LD_LIBRARY_PATH:-}"
cd "$ROOT/gate/pnr" || exit 1
nohup setsid timeout -k 10 9000 "$OR" -no_init -exit "$ROOT/gate/pnr/pipeline_route.tcl" \
    > "$ROOT/gate/logs/pnr-pipe5-raw.log" 2>&1 < /dev/null &
disown 2>/dev/null || true
sleep 5
echo "started pid=$(pgrep -f 'openroad -no_init' | head -1)"
date '+%T'
