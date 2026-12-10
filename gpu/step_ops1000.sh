#!/usr/bin/env bash
# 在 GPU 上跑官方 1000 题：准备源码 -> configure -> 构建 -> rtlsim -> 对比。
#
# 用法：bash gpu/step_ops1000.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

say "1/4 准备算子源码"
bash "$ROOT/gpu/tools/make_ops_app.sh" || exit 1

say "2/4 configure（让新 app 进入构建树）"
cd "$VX/build" || exit 1
../configure --xlen=32 --tooldir="$HOME/tools" > /dev/null 2>&1 || { echo "configure 失败"; exit 1; }
sed -i 's/-Wfatal-errors -Werror/-Wfatal-errors -Werror -Wno-error=dangling-reference/' \
    sw/runtime/simx/Makefile sim/simx/Makefile
echo "configure 完成"

say "3/4 找官方输入"
INPUT=$(ls -t "$ROOT"/sources/build/student-mini/input-v1/*/inputs.bin 2>/dev/null | head -1)
if [ -z "$INPUT" ]; then
    echo "找不到 inputs.bin"
    exit 1
fi
echo "输入: $INPUT"
cp "$INPUT" "$VX/build/tests/regression/w8a8ops/inputs.bin"

say "4/4 构建并跑（约 30-50 分钟）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8ops 2>&1 | tail -25
