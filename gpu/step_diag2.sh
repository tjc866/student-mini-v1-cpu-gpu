#!/usr/bin/env bash
# 在 MUL 路径（操作数已证实正确）下，用 DIAG 模式打印 lane 收到的两个操作数。
#
# 以 [1] value=219863(0x35AD7) scale=0x3d000000 为例：
#   期望 actual = {0x3D00, 0x5AD7} = 1023619799
#
# 用法：bash gpu/step_diag2.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/2 部署 lane"
cp -v "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv" || exit 1

say "2/2 rtlsim（DIAG=1，约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DW8A8_DIAG=1" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | grep -E "error: \[[0-9]+\]|Found|PASSED|FAILED|PERF" | head -10
