#!/usr/bin/env bash
# A/B 对照：把 EXT3 临时降级成普通 MUL（去掉 imm20 标记）。
#   期望 actual == value * scale_bits（两个寄存器的整数乘积）
#   若成立 -> EXT3 的操作数取用正常，问题在我们的标记
#   若为 0 -> EXT3 解码路径本身不取操作数
#
# 用法：bash gpu/step_ab_mul.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
DEC="$VX/hw/rtl/core/VX_decode.sv"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/2 临时去掉标记（变成普通 MUL）"
cp "$DEC" "$DEC.bak"
sed -i "s/op_args.alu.imm20 = 16'h05A8;/op_args.alu.imm20 = 16'h0000;/" "$DEC"
grep -n "imm20 = 16'h" "$DEC" | head -3

say "2/2 rtlsim（约 30-40 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=3" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 2>&1 | grep -E "error: \[[0-9]+\]|PASSED|FAILED|PERF" | head -6

say "恢复解码器"
cp "$DEC.bak" "$DEC"
echo "已恢复"
