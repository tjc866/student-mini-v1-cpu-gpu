#!/usr/bin/env bash
# Run the Vortex NanoChat rtlsim on a given image dir (must contain image.bin + student_mini_native_image.h).
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
V=$ROOT/sources/third_party/src/vortex
NS=$V/tests/regression/nano
NB=$V/build/tests/regression/nano
D=$1
LOG=$(realpath -m "$2")
cp "$D/image.bin" "$NS/image.bin"
cp "$D/image.bin" "$NB/image.bin"
cp "$D/student_mini_native_image.h" "$NS/student_mini_native_image.h"
touch "$NS/kernel.cpp" "$NS/operator_scalar.c" "$NS/student_mini_native_nano.c"
cd "$V/build" || exit 1
timeout 900 env CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" make -C ./tests/regression/nano run-rtlsim > "$LOG" 2>&1
echo "rc=$?"
grep -aE '^status=|^tokens:|^PERF:' "$LOG" | tail -3
