#!/usr/bin/env bash
set -u
O=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
echo "=== CMakeLists spdlog/fmt lines ==="; grep -n -iE 'spdlog|fmt' "$O/CMakeLists.txt" | head -60
echo "=== build/third-party ==="; ls "$O/build/third-party" 2>&1 | head
echo "=== _deps ==="; ls "$O/build/_deps" 2>&1 | head
echo "=== src full ==="; ls "$O/src" 2>&1
echo "=== spdlog cmake config ==="; ls /usr/lib/x86_64-linux-gnu/cmake/spdlog/ 2>&1
grep -rn "SPDLOG_FMT_EXTERNAL\|fmt::fmt\|INTERFACE_LINK" /usr/lib/x86_64-linux-gnu/cmake/spdlog/*.cmake 2>&1 | head -20
echo "=== libspdlog symbols ==="; nm -DC /usr/lib/x86_64-linux-gnu/libspdlog.so.1.15 2>/dev/null | grep -m5 "log_msg::log_msg"
echo "=== fmt libs ==="; ls /usr/lib/x86_64-linux-gnu/libfmt* 2>&1
echo "=== version ==="; grep -m2 -n "OPENROAD_VERSION\|project(" "$O/CMakeLists.txt"
echo "=== link log tail ==="; tail -30 "$O/build/openroad_build.log" 2>&1
