#!/usr/bin/env bash
# 用 verilator 5.040 跑 lane 的 4741 条向量，复现 GPU 上的行为。
# 若这里失败 -> 是 5.040 的语义差异，可在 1 分钟内迭代修复。
#
# 用法：bash gpu/step_tb5040.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="$HOME/tools/verilator-5.040/bin:$PATH"

echo "using: $(command -v verilator)"
verilator --version

bash "$ROOT/gpu/run.sh"
