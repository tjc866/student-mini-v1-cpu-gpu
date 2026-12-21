#!/usr/bin/env bash
# Record the Vortex top port trace for the GPU NanoChat session (image 0a7fb585).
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
rm -f "$NB/vortex_port_trace.txt" "$NB/w8a8_lane_dump.txt"
cd "$V/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DVX_W8A8_DUMP -DVX_PORT_TRACE" \
  timeout 2400 make -C ./tests/regression/nano run-rtlsim > "$ROOT/gate/logs/gpu-nano-porttrace.log" 2>&1
echo "rc=$?"
grep -aE '^status=|^tokens:|^PERF:' "$ROOT/gate/logs/gpu-nano-porttrace.log" | tail -3
ls -la "$NB/vortex_port_trace.txt" 2>/dev/null
cp "$NB/vortex_port_trace.txt" "$ROOT/gate/logs/vortex-nano-porttrace.txt" 2>/dev/null
