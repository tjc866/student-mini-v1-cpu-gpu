#!/usr/bin/env bash
# Variant of gpu_nano_port_trace_zeroinit.sh: add -DSYNTHESIS so the RTL simulation takes the
# same RAM implementation branches as the synthesized netlist (no -DASIC: RAMs stay behavioural).
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
V=$ROOT/sources/third_party/src/vortex
NS=$V/tests/regression/nano
NB=$V/build/tests/regression/nano
D=$ROOT/sources/build/student-mini/selected-native-image/0a7fb585f83b22a93e9bb9aa61b5583d1c0b2c44d82b9638aefc7a4af7838175

sed -i 's/^VL_FLAGS += --x-initial unique --x-assign unique$/VL_FLAGS += --x-initial 0 --x-assign 0/' \
  "$V/build/sim/rtlsim/Makefile"
grep -n 'x-initial' "$V/build/sim/rtlsim/Makefile"
rm -rf "$V/build/sim/rtlsim/rtlsim.obj_dir"

cp "$D/image.bin" "$NS/image.bin"
cp "$D/image.bin" "$NB/image.bin"
cp "$D/student_mini_native_image.h" "$NS/student_mini_native_image.h"
touch "$NS/kernel.cpp" "$NS/operator_scalar.c" "$NS/student_mini_native_nano.c"
rm -f "$NB/vortex_port_trace.txt" "$NB/vortex_icache_trace.txt"
cd "$V/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DVX_W8A8_DUMP -DVX_PORT_TRACE -DSYNTHESIS" \
  timeout 5400 make -C ./tests/regression/nano run-rtlsim > "$ROOT/gate/logs/gpu-nano-porttrace-syn.log" 2>&1
echo "rc=$?"
grep -aE '^status=|^tokens:|^PERF:' "$ROOT/gate/logs/gpu-nano-porttrace-syn.log" | tail -3
tail -5 "$ROOT/gate/logs/gpu-nano-porttrace-syn.log" | cut -c1-200
cp "$NB/vortex_port_trace.txt" "$ROOT/gate/logs/vortex-nano-porttrace-syn.txt" 2>/dev/null
