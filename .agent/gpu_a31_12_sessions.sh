#!/usr/bin/env bash
# A3.1 GPU: run all 12 frozen NanoChat sessions on the Vortex RTL simulator.
# For each image dir: swap image.bin + student_mini_native_image.h into the nano test
# (source tree for compile header, build tree for runtime image), rebuild+run from build/.
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
V=$ROOT/sources/third_party/src/vortex
NS=$V/tests/regression/nano
NB=$V/build/tests/regression/nano
OUT=$ROOT/gate/logs/gpu-nano-12.txt
: > "$OUT"
for d in "$ROOT"/sources/build/student-mini/selected-native-image/*/; do
  h=$(basename "$d" | cut -c1-8)
  cp "$d/image.bin" "$NS/image.bin"
  cp "$d/image.bin" "$NB/image.bin"
  cp "$d/student_mini_native_image.h" "$NS/student_mini_native_image.h"
  touch "$NS/kernel.cpp" "$NS/operator_scalar.c" "$NS/student_mini_native_nano.c"   # header changed: force kernel rebuild
  cd "$V/build" || exit 1
  timeout 1500 env CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" make -C ./tests/regression/nano run-rtlsim > "$ROOT/gate/logs/gpu-nano-$h.log" 2>&1
  rc=$?
  {
    echo "== $h rc=$rc =="
    grep -aE '^status=|^tokens:|^PERF:' "$ROOT/gate/logs/gpu-nano-$h.log" | tail -3
  } >> "$OUT"
  echo "done $h rc=$rc" >> "$ROOT/gate/logs/gpu-nano-12.progress"
done
echo ALL_DONE >> "$OUT"
