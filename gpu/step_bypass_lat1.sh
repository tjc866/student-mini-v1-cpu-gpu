#!/usr/bin/env bash
# 最终判别：旁路（输出 rs1）+ 1 拍延迟。
#   若 actual == value          -> rs1 取对了，问题在算术
#   若 actual 是别的数（指针等）-> rs1 是脏的，问题在 lane 的输入接线
#
# 用法：bash gpu/step_bypass_lat1.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/2 部署 lane"
cp -v "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv" || exit 1

say "2/2 rtlsim（BYPASS=1 + LATENCY=1，约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=1 -DW8A8_BYPASS=1" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | grep -E "error: \[[0-9]+\]|PASSED|FAILED|PERF" | head -6
