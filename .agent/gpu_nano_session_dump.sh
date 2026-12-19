#!/usr/bin/env bash
# A3.5 GPU (transaction level): run the GPU NanoChat session ("你叫什么", image 0a7fb585)
# with the w8a8_lane dump enabled, to capture its lane transactions.
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
V=$ROOT/sources/third_party/src/vortex
NS=$V/tests/regression/nano
NB=$V/build/tests/regression/nano
D=$ROOT/sources/build/student-mini/selected-native-image/0a7fb585f83b22a93e9bb9aa61b5583d1c0b2c44d82b9638aefc7a4af7838175
cp "$D/image.bin" "$NS/image.bin"
cp "$D/image.bin" "$NB/image.bin"
cp "$D/student_mini_native_image.h" "$NS/student_mini_native_image.h"
touch "$NS/kernel.cpp" "$NS/operator_scalar.c" "$NS/student_mini_native_nano.c"
rm -f "$NB/w8a8_lane_dump.txt"
cd "$V/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DVX_W8A8_DUMP" \
  timeout 1800 make -C ./tests/regression/nano run-rtlsim > "$ROOT/gate/logs/gpu-nano-session-dump.log" 2>&1
echo "rc=$?"
grep -aE '^status=|^tokens:|^PERF:' "$ROOT/gate/logs/gpu-nano-session-dump.log" | tail -3
ls -la "$NB/w8a8_lane_dump.txt" 2>/dev/null
cp "$NB/w8a8_lane_dump.txt" "$ROOT/gate/logs/w8a8_lane_dump_nano.txt" 2>/dev/null
