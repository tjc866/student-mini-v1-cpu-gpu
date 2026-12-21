#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$VX/build" || exit 1
export CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DCOURSE_W8A8_GPU=1"
timeout 1800 make -C sw/runtime/rtlsim > /tmp/mk_rtlsim.log 2>&1
echo "rtlsim rc=$?"
tail -3 /tmp/mk_rtlsim.log
ls -lt sw/runtime/librtlsim.so | head -1
