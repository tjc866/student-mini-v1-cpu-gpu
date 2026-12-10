#!/usr/bin/env bash
# 跑优化后的 1000 题，并与基线对比。
#
# 用法：bash cpu/step_run1000.sh [delivery|both]
#   delivery  Q511 硬件 + RQ8 软件（默认）
#   both      两个都走硬件（实验）
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/sources"
MODE="${1:-delivery}"

say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

say "1/4 设置绑定：$MODE"
cd "$ROOT" || exit 1
python3 cpu/tools/set_binding.py "$MODE" || exit 1

say "2/4 导出输入"
cd "$SRC" || exit 1
export PATH="$SRC/.venv/bin:$PATH"
export PYTHON="$SRC/.venv/bin/python"
export COURSE_W8A8_MMIO=1

V=$(find build/student-mini/golden-v1 -name vectors.jsonl | head -1)
EXPORT_OUT=$(.venv/bin/python scripts/export_student_mini_input.py \
               --vectors "$V" --output build/student-mini/input-v1 2>&1)
I=$(printf '%s' "$EXPORT_OUT" | python3 -c "import sys,json;print(json.load(sys.stdin)['work'])" 2>/dev/null)
if [ -z "$I" ]; then
    # 这个绑定之前导出过：目录已存在，直接复用
    I=$(printf '%s' "$EXPORT_OUT" | sed -n "s/.*File exists: '\([^']*\)'.*/\1/p" | head -1)
    if [ -n "$I" ] && [ -d "$I" ]; then
        echo "（该绑定已导出过，复用）"
    else
        echo "导出失败，原始输出："
        echo "$EXPORT_OUT" | tail -6
        exit 1
    fi
fi
echo "输入: $I"

say "3/4 构建并跑 1000 题（约 20 分钟）"
.venv/bin/python scripts/run_student_mini_cpu.py --input-dir "$I" || exit 1

say "4/4 与基线对比"
W=$(ls -dt "$SRC"/build/student-mini/cpu/*/ 2>/dev/null | head -1)
BASE="$SRC/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c"
if [ -f "$BASE/console.log" ]; then
    cd "$ROOT" || exit 1
    python3 cpu/tools/compare_two_runs.py --base "$BASE/console.log" --cand "$W/console.log" \
        --records data/records/cpu.jsonl
else
    echo "找不到基线：$BASE"
fi
