#!/usr/bin/env bash
# 更大规模的 w8a8 端到端验证（-n 256，即 1024 个点 -> 4096 个点），存证据。
#
# 用法：bash gpu/step_big.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
LOG="$ROOT/gpu/evidence/rtlsim-w8a8-n256.log"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

mkdir -p "$ROOT/gpu/evidence"

say "rtlsim，-n 256（4096 个点）"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 --args="-n256" > "$LOG" 2>&1
RC=$?

say "结果"
grep -E "number of points|PASSED|FAILED|Found|PERF" "$LOG" | tail -6
echo "日志: $LOG"
exit $RC
