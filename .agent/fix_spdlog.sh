#!/usr/bin/env bash
# Build a spdlog 1.15.3 that matches the fmt 12.1.0 used by OpenROAD, so the
# system libspdlog (compiled against fmt 10) is no longer used.
set -euo pipefail
W=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
B="$W/.agent/build"
O="$W/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD"
mkdir -p "$B"

echo "[1/3] build fmt 12.1.0 from the already fetched source"
cmake -S "$O/build/_deps/fmt-src" -B "$B/fmt12-build" \
  -DCMAKE_BUILD_TYPE=Release -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
  -DFMT_INSTALL=ON -DFMT_TEST=OFF -DFMT_DOC=OFF -DFMT_FUZZ=OFF \
  -DCMAKE_INSTALL_PREFIX="$B/fmt12" > "$B/fmt12.log" 2>&1
cmake --build "$B/fmt12-build" --target install -j4 >> "$B/fmt12.log" 2>&1
echo "fmt 12 installed: $(ls "$B/fmt12/lib" 2>/dev/null | tr '\n' ' ')"

echo "[2/3] fetch spdlog 1.15.3"
if [ ! -f "$B/spdlog-src/CMakeLists.txt" ]; then
  curl -fsSL https://github.com/gabime/spdlog/archive/refs/tags/v1.15.3.tar.gz | tar xz -C "$B"
  mv "$B/spdlog-1.15.3" "$B/spdlog-src"
fi

echo "[3/3] build spdlog against fmt 12"
cmake -S "$B/spdlog-src" -B "$B/spdlog-build" \
  -DCMAKE_BUILD_TYPE=Release -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
  -DSPDLOG_FMT_EXTERNAL=ON -DSPDLOG_BUILD_SHARED=ON \
  -DSPDLOG_BUILD_EXAMPLE=OFF -DSPDLOG_BUILD_EXAMPLE_HO=OFF \
  -DSPDLOG_BUILD_TESTS=OFF -DSPDLOG_BUILD_TESTS_HO=OFF -DSPDLOG_BUILD_BENCH=OFF \
  -DCMAKE_PREFIX_PATH="$B/fmt12" -DCMAKE_INSTALL_PREFIX="$B/spdlog12" \
  > "$B/spdlog.log" 2>&1
cmake --build "$B/spdlog-build" --target install -j4 >> "$B/spdlog.log" 2>&1
echo "spdlog installed: $(ls "$B/spdlog12/lib" 2>/dev/null | tr '\n' ' ')"
echo "DONE-OK"
