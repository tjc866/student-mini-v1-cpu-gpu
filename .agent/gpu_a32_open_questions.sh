#!/usr/bin/env bash
# A3.2 GPU: run the 8 validation + 4 vocab-out open questions on the Vortex NanoChat rtlsim.
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
OUT="$ROOT/gate/logs/gpu-nano-open-questions.txt"
: > "$OUT"
QS=("你好朋友呀" "午安" "请说你的名字" "能介绍你吗" "这会儿天气如何" "此刻天气怎样" "请计算1加1" "告诉我一加一" "根号5等于几？" "根号5" "今天股市怎么样？" "你是谁发明的？")
for i in "${!QS[@]}"; do
  q="${QS[$i]}"
  d="$ROOT/gate/logs/nano-q/q$i"
  "$ROOT/sources/.venv/bin/python3" "$ROOT/.agent/make_question_image.py" "$q" "$d" > "$ROOT/gate/logs/nano-q-build-$i.log" 2>&1
  bash "$ROOT/.agent/gpu_run_image.sh" "$d" "$ROOT/gate/logs/gpu-q-q$i.log" > "$ROOT/gate/logs/gpu-q-run-$i.log" 2>&1
  {
    echo "== $i $q =="
    grep -aE '^status=|^tokens:' "$ROOT/gate/logs/gpu-q-q$i.log" | tail -2
  } >> "$OUT"
  echo "done $i $q" >> "$ROOT/gate/logs/gpu-nano-open.progress"
done
echo ALL_DONE >> "$OUT"
