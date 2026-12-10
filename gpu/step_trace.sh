#!/usr/bin/env bash
# 逐拍打印 w8a8 指令在 ALU 里的真实信号（valid/ready/操作数/结果）。
# 这是确定性定位，不是试错。
#
# 用法：bash gpu/step_trace.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/2 部署 lane"
cp -v "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv" || exit 1

say "2/2 rtlsim + 逐拍 trace（约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DW8A8_TRACE" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | grep -E "W8A8TRACE|Found|PASSED|FAILED|PERF" | head -20
