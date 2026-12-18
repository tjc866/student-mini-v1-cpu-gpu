#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
V=$ROOT/sources/third_party/src/vortex
NS=$V/tests/regression/nano
NB=$V/build/tests/regression/nano
D=$ROOT/sources/build/student-mini/selected-native-image/2cc31bf13fb9b88db4c56c9287c44ba8b0362495c98a635bbfe63e2d188c574b
cp "$D/image.bin" "$NS/image.bin"
cp "$D/image.bin" "$NB/image.bin"
cp "$D/student_mini_native_image.h" "$NS/student_mini_native_image.h"
touch "$NS/kernel.cpp" "$NS/operator_scalar.c" "$NS/student_mini_native_nano.c"
cd "$V/build" || exit 1
timeout 600 env CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" make -C ./tests/regression/nano run-rtlsim > "$ROOT/gate/logs/gpu-nano-t2.log" 2>&1
echo rc=$?
grep -aE '^status=|^tokens:|PERF' "$ROOT/gate/logs/gpu-nano-t2.log"
