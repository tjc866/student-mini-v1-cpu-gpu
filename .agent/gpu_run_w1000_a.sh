#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
APP=$VX/build/tests/regression/w8a8ops
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$APP" || exit 1
LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" VORTEX_DRIVER=rtlsim \
  timeout 3600 ./w8a8ops -w -f inputs.bin -o result-w1000-a.txt > /tmp/w1000a.log 2>&1
echo "rc=$?"
tail -3 /tmp/w1000a.log
cd "$ROOT" && python3 gpu/tools/compare_ops.py "$APP/result-w1000-a.txt" 2>&1 | tail -5
