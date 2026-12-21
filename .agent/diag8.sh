#!/usr/bin/env bash
set -u
echo "=== net test ==="
curl -sI --max-time 15 https://github.com/gabime/spdlog/archive/refs/tags/v1.15.3.tar.gz 2>&1 | head -3
echo "=== spdlog bundled fmt ==="
ls /usr/include/spdlog/fmt/bundled 2>&1 | head -5
echo "=== fmt12 install possible? ==="
ls /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/_deps/fmt-build 2>&1
echo "=== spdlog config requires fmt? ==="
sed -n '30,60p' /usr/lib/x86_64-linux-gnu/cmake/spdlog/spdlogConfig.cmake
echo "=== disk ==="; df -h /mnt/d | tail -1; nproc; free -g | head -2
