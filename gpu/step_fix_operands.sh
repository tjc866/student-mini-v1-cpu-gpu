#!/usr/bin/env bash
# 复用 MUL 的操作数路径后重新验证 w8a8 指令。
#
# 改动：
#   decode    op_type = INST_M_MUL（操作数收集器认得），imm20 = 0x05A8 作为标记
#   muldiv    is_w8a8_op = (imm20 == 0x05A8)
#
# 用法：bash gpu/step_fix_operands.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/2 部署 lane（正常计算模式）"
cp -v "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv" || exit 1

say "2/2 rtlsim（约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=3" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | grep -E "error: \[[0-9]+\]|PASSED|FAILED|PERF" | head -10
