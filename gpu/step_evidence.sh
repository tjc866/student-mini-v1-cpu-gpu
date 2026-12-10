#!/usr/bin/env bash
# 跑 w8a8 端到端测试并把完整日志存进 evidence。
#
# 用法：bash gpu/step_evidence.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VX="$ROOT/sources/third_party/src/vortex"
LOG="$ROOT/gpu/evidence/rtlsim-w8a8.log"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

mkdir -p "$ROOT/gpu/evidence"

say "跑 rtlsim 并保存日志"
cd "$VX/build" || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" \
  ./ci/blackbox.sh --driver=rtlsim --app=w8a8 > "$LOG" 2>&1
RC=$?

say "结果"
grep -E "PASSED|FAILED|Found|PERF" "$LOG" | tail -5
echo "完整日志: $LOG"
exit $RC
