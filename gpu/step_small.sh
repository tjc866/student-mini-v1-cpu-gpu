#!/usr/bin/env bash
# 用前 8 道题跑一次，判断错误是否与规模/调度有关。
#
# 用法：bash gpu/step_small.sh [题数]
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
N="${1:-8}"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

INPUT=$(ls -t "$ROOT"/sources/build/student-mini/input-v1/*/inputs.bin | head -1)
BYTES=$((N * 1936))
say "取前 $N 道题（$BYTES 字节）"
head -c "$BYTES" "$INPUT" > "$VX/build/tests/regression/w8a8ops/small.bin"

cd "$VX/build/tests/regression/w8a8ops" || exit 1
LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" \
  VORTEX_DRIVER=rtlsim ./w8a8ops -f small.bin -o small-result.txt 2>&1 | grep -E "cases|PERF|DONE" | head -4

say "对比前 $N 条"
cd "$ROOT" || exit 1
python3 gpu/tools/compare_ops.py "$VX/build/tests/regression/w8a8ops/small-result.txt" 2>&1 | head -12
