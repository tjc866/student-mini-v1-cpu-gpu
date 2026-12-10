#!/usr/bin/env bash
# 常量实验：lane 恒输出 0xDEADBEEF，验证"lane -> 写回 rd"这一段是否通。
#
#   内存里出现 DEADBEEF -> 写回通路正常，问题在操作数/算术
#   内存里仍是 0       -> 写回通路本身有问题（仲裁或 header）
#
# 用法：bash gpu/step_const.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/2 部署常量版 lane"
cp -v "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv" || exit 1

say "2/2 rtlsim（CONST=1，约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=3 -DW8A8_CONST=1" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | grep -E "error: \[[0-9]+\]|PASSED|FAILED|PERF" | head -8
