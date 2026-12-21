#!/usr/bin/env bash
set -u
O=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
ORFS=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts
echo "=== root CMakeLists fmt/spdlog/FetchContent ==="
grep -n -iE "fetchcontent|fmt|spdlog" "$O/CMakeLists.txt" | head -60
echo "=== any FetchContent_Declare in tree ==="
grep -rn "FetchContent_Declare" "$O" --include=CMakeLists.txt --include=*.cmake 2>/dev/null | head -20
echo "=== src/CMakeLists 200-240 ==="
sed -n '200,245p' "$O/src/CMakeLists.txt"
echo "=== ORFS openroad cmake block ==="
grep -n -B5 -A25 "OpenROAD/build" "$ORFS/build_openroad.sh" | head -80
echo "=== fetched fmt version ==="
grep -m3 -nE "FMT_VERSION|[0-9]+\.[0-9]+\.[0-9]+" "$O/build/_deps/fmt-src/include/fmt/core.h" 2>/dev/null | head -3
