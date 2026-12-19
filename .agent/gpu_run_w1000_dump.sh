#!/usr/bin/env bash
# GPU 1000-question run with the w8a8_lane port dump enabled (VX_W8A8_DUMP).
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
APP=$VX/build/tests/regression/w8a8ops
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$APP" || exit 1
rm -f w8a8_lane_dump.txt
LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" VORTEX_DRIVER=rtlsim \
  timeout 3600 ./w8a8ops -w -f inputs.bin -o result-w1000-dump.txt > "$ROOT/gate/logs/gpu-1000-lane-dump.log" 2>&1
echo "rc=$?"
tail -3 "$ROOT/gate/logs/gpu-1000-lane-dump.log"
ls -la w8a8_lane_dump.txt 2>/dev/null
cp w8a8_lane_dump.txt "$ROOT/gate/logs/w8a8_lane_dump_1000.txt" 2>/dev/null
