#!/usr/bin/env bash
set -u
O=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
W=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
echo "=== os ==="; cat /etc/os-release | head -4; gcc --version | head -1; cmake --version | head -1
echo "=== cmake dir ==="; ls "$O/cmake" 2>&1
echo "=== grep spdlog in cmake files ==="; grep -rn -i "spdlog" "$O/cmake" "$O/src/CMakeLists.txt" 2>&1 | head -40
echo "=== GetFmt ==="; cat "$O/cmake/GetFmt.cmake" 2>&1 | head -60
echo "=== install script deps ==="; grep -n -iE "spdlog|fmt|zstd|openroad" "$W/sources/scripts/install_and_run_p1_p4.sh" | head -40
