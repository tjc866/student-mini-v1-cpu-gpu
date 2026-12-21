#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$VX/build" || exit 1
export CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DCOURSE_W8A8_GPU=1"
timeout 1800 make -C hw -j4 > /tmp/mk_hw3.log 2>&1
echo "hw rc=$?"
tail -3 /tmp/mk_hw3.log
timeout 1800 make -C sim -j4 > /tmp/mk_sim3.log 2>&1
echo "sim rc=$?"
tail -3 /tmp/mk_sim3.log
ls -lt sw/runtime/librtlsim.so | head -1
