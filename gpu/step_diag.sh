#!/usr/bin/env bash
# 双操作数诊断：lane 输出 {scale[31:16], value[15:0]}，一次看清两个操作数。
# 用 LATENCY=1，保证组合值与消费同拍。
#
# 判读（以第 5 条为例，value=318057=0x4DA69，scale=0x3c800000 为例）：
#   期望 actual = 0x3C80_DA69 = 1015021673
#   若 actual=0 或其它 -> 操作数在消费那一拍不是我们以为的值
#
# 用法：bash gpu/step_diag.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/2 部署诊断版 lane"
cp -v "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv" || exit 1

say "2/2 rtlsim（DIAG=1 + LATENCY=1，约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=1 -DW8A8_DIAG=1" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | grep -E "error: \[[0-9]+\]|PASSED|FAILED|PERF" | head -8
