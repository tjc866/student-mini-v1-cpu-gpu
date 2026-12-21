#!/usr/bin/env bash
set -u
W=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
O=$W/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
echo "=== root ==="; ls -la "$W" | head -40
echo "=== src dir ==="; ls "$W/sources/third_party/src" 2>&1 | head -20
echo "=== openroad build top ==="; ls "$O/build" 2>&1 | head -25
echo "=== cmake cache spdlog/fmt ==="; grep -iE 'spdlog|fmt' "$O/build/CMakeCache.txt" 2>&1 | head -40
echo "=== system packages ==="; dpkg -l 2>/dev/null | grep -iE 'libspdlog|libfmt' | head
echo "=== openroad src ==="; ls "$O/src" 2>&1 | head -25
echo "=== git ==="; git -C "$O" rev-parse --short HEAD 2>&1; git -C "$O" status --short 2>&1 | head -10
echo "=== openroad binary ==="; ls -la "$O/build/src/openroad" 2>&1
echo "=== spdlog submodule ==="; ls "$O/src/third-party" 2>/dev/null | head -20; ls "$O/src/../../" 2>/dev/null | head -5
