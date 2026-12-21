#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
APP=$VX/build/tests/regression/w8a8ops
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$APP" || exit 1
ls -l inputs_small.bin 2>/dev/null || head -c $((1936*12)) inputs.bin > inputs_small.bin
LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" VORTEX_DRIVER=rtlsim \
  timeout 900 ./w8a8ops -w -f inputs_small.bin -o result-w.txt 2>&1 | tail -4
echo "--- compare:"
cd "$ROOT" && python3 gpu/tools/compare_ops.py "$APP/result-w.txt" 2>&1 | tail -5
