#!/usr/bin/env bash
# 一步完成：切探针2 -> 导出输入 -> 构建 -> 跑 1 题 -> 打印 PROBE2
#
# 用法：bash cpu/step_probe2.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/sources"
cd "$ROOT" || exit 1

say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

say "1/4 切到探针 2"
python3 cpu/tools/patch_mmio_probe2.py || exit 1

say "2/4 导出输入"
cd "$SRC" || exit 1
export PATH="$SRC/.venv/bin:$PATH"
export PYTHON="$SRC/.venv/bin/python"
export COURSE_W8A8_MMIO=1

V=$(find build/student-mini/golden-v1 -name vectors.jsonl | head -1)
I=$(.venv/bin/python scripts/export_student_mini_input.py --vectors "$V" --output build/student-mini/input-v1 2>/dev/null \
     | python3 -c "import sys,json;print(json.load(sys.stdin)['work'])" 2>/dev/null)
if [ -z "$I" ] || [ ! -d "$I" ]; then
    I=$(ls -dt build/student-mini/input-v1/*/ | head -1)
    echo "（复用最近的输入目录）"
fi
echo "输入: $I"

say "3/4 构建并跑 1 题（约 15 分钟）"
.venv/bin/python scripts/run_student_mini_cpu.py --input-dir "$I" --limit 1

say "4/4 PROBE2"
W=$(ls -dt build/student-mini/cpu/*/ 2>/dev/null | head -1)
grep "PROBE2" "$W/console.log" | head -4 || echo "（没有 PROBE2 输出）"
