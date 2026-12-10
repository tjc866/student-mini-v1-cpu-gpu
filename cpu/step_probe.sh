#!/usr/bin/env bash
# 一步完成：导出输入 -> 编译 -> 跑 5 题 -> 抓 PROBE 行
#
# 用法：bash cpu/step_probe.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/sources"
cd "$SRC" || { echo "进不去 $SRC"; exit 1; }

export PATH="$SRC/.venv/bin:$PATH"
export PYTHON="$SRC/.venv/bin/python"
export COURSE_W8A8_MMIO=1

say()  { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

say "1/4 找向量并导出输入"
V=$(find build/student-mini/golden-v1 -name vectors.jsonl | head -1)
[ -z "$V" ] && { echo "找不到 vectors.jsonl"; exit 1; }

I=$(.venv/bin/python scripts/export_student_mini_input.py --vectors "$V" --output build/student-mini/input-v1 2>/dev/null \
     | python3 -c "import sys,json;print(json.load(sys.stdin)['work'])" 2>/dev/null)
if [ -z "$I" ] || [ ! -d "$I" ]; then
    I=$(ls -dt build/student-mini/input-v1/*/ | head -1)
    echo "（导出跳过，复用最近的输入目录）"
fi
echo "输入: $I"

say "2/4 构建并跑 5 题（约 15 分钟）"
.venv/bin/python scripts/run_student_mini_cpu.py --input-dir "$I" --limit 5
RC=$?

say "3/4 找本次输出目录"
W=$(ls -dt build/student-mini/cpu/*/ 2>/dev/null | head -1)
echo "工作目录: $W"

say "4/4 PROBE 输出"
if [ -f "$W/console.log" ]; then
    grep "PROBE" "$W/console.log" | head -8 || echo "（没有 PROBE 行）"
else
    echo "console.log 不存在，构建可能失败"
fi

say "结果"
tail -3 "$W/build.log" 2>/dev/null
exit $RC
