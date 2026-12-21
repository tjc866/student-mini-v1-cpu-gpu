#!/usr/bin/env bash
set -u
O=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
ORFS=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts
echo "=== fmt in src/CMakeLists ==="; grep -n -iE "fmt" "$O/src/CMakeLists.txt" | head -30
echo "=== fetched fmt version ==="; grep -m5 -nE "VERSION|project" "$O/build/_deps/fmt-src/CMakeLists.txt" | head -5
echo "=== system fmt config ==="; ls /usr/lib/x86_64-linux-gnu/cmake/fmt 2>&1; grep -m3 -n "PACKAGE_VERSION\|FMT_VERSION" /usr/lib/x86_64-linux-gnu/cmake/fmt/fmt-config-version.cmake 2>&1
echo "=== zstd dev ==="; dpkg -l | grep -i zstd; ls /usr/include/zstd.h 2>&1
echo "=== sudo ==="; sudo -n true 2>&1 && echo "SUDO_NOPASSWD_OK" || echo "SUDO_NEEDS_PASSWORD"
echo "=== build_openroad args ==="; grep -n -A20 "cmake " "$ORFS/build_openroad.sh" | head -80
