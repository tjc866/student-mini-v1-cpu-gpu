#!/usr/bin/env bash
# 用 rtlsim（真 RTL）跑 w8a8 指令测试。
#
# 前置：新增了 tests/regression/w8a8 目录，必须重新 configure；
#       configure 会覆盖 build 下的 Makefile，所以三个编译补丁要重打。
#
# 用法：bash gpu/step_rtlsim.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/3 重新 configure（让新的 w8a8 测试进入构建树）"
cd "$VX/build" || exit 1
../configure --xlen=32 --tooldir="$HOME/tools" || exit 1

say "2/3 重打三个编译补丁"
# GCC 15 的新警告 / Verilator 5.040 的 DFG 崩溃 / Vortex 自带的组合环警告
sed -i 's/-Wfatal-errors -Werror/-Wfatal-errors -Werror -Wno-error=dangling-reference/' \
    sw/runtime/simx/Makefile sim/simx/Makefile
sed -i 's/^VL_FLAGS += -DSV_DPI$/VL_FLAGS += -DSV_DPI -fno-dfg -Wno-fatal -Wno-UNOPTFLAT/' \
    hw/unittest/core/Makefile
grep -c "dangling-reference" sw/runtime/simx/Makefile sim/simx/Makefile
grep -c "fno-dfg" hw/unittest/core/Makefile

say "3/3 rtlsim 跑 w8a8（首次编译整个 GPU，约 30-60 分钟）"
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=3" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | tail -40
