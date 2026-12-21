#!/usr/bin/env bash
set -uo pipefail
W=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
B="$W/.agent/build"
O="$W/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD"
cd "$O/build"
echo "=== reconfigure with our spdlog ==="
cmake -Dspdlog_DIR="$B/spdlog12/lib/cmake/spdlog" . > "$B/openroad-reconf.log" 2>&1
grep -m3 -iE "spdlog|Configuring done|Generating done|Error" "$B/openroad-reconf.log" | tail -10
echo "=== build openroad ==="
/usr/bin/time -f "WALL %E MAXRSS %MKB" make -j4 openroad > "$B/openroad-build2.log" 2>&1
echo "EXIT=$?"
tail -15 "$B/openroad-build2.log"
