#!/usr/bin/env bash
set -u
O=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
echo "=== sta CMakeLists 420-470 ==="; sed -n '420,475p' "$O/src/sta/CMakeLists.txt"
echo "=== fetched fmt version ==="; grep -rn "FMT_VERSION " "$O/build/_deps/fmt-src/include/fmt/base.h" 2>/dev/null | head -2
grep -rn "define FMT_VERSION" "$O/build/_deps/fmt-src/include/fmt/"*.h 2>/dev/null | head -3
echo "=== fetched fmt git ==="; ls "$O/build/_deps/fmt-src" | head; git -C "$O/build/_deps/fmt-src" describe --tags 2>&1 | head -2
echo "=== link error context in log ==="; grep -n -B5 -A10 "undefined reference" "$O/build/openroad_build.log" 2>/dev/null | tail -30
