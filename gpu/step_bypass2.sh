#!/usr/bin/env bash
# 对齐版旁路实验：lane 把输入值经同一条寄存器链送出。
# 若写回值 == 输入值，则"操作数 -> 写回"通路正确；否则通路有问题。
#
# 用法：bash gpu/step_bypass2.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/3 单元向量：确认重构后 lane 仍然正确（约 1 分钟）"
bash "$ROOT/gpu/run.sh" || { echo "单元向量失败，先别跑真机"; exit 1; }

say "2/3 部署旁路版 lane"
cp -v "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv" || exit 1

say "3/3 rtlsim（BYPASS=1，约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=3 -DW8A8_BYPASS=1" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | tail -20
