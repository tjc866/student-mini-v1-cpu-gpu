#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
export PATH="$PWD/sources/.venv/bin:$PATH"
PY=sources/.venv/bin/python3
LOG=gate/logs/nano-rest2.txt
# 已完成（8 位前缀）
DONE="0a7fb585 2cc31bf1 2f4bd781 6355661e 7de13d49 82311220 8dff2c5c"
for d in sources/build/student-mini/selected-native-image/*/; do
    name=$(basename "$d"); short=${name:0:8}
    case " $DONE " in *" $short "*) echo "跳过 $short" >> "$LOG"; continue;; esac
    echo "--- $short $(date '+%T')" >> "$LOG"
    rm -rf sources/build/student-mini/native-cpu/* 2>/dev/null
    timeout -k 10 2400 "$PY" sources/scripts/run_student_mini_native_cpu.py \
        --image-dir "${d%/}" > /tmp/nano5-$short.log 2>&1
    echo "    rc=$?" >> "$LOG"
    w=$(ls -dt sources/build/student-mini/native-cpu/*/ 2>/dev/null | head -1)
    if [ -n "$w" ] && [ -f "$w/console.log" ]; then
        echo "    tokens: $(grep -o 'token=[0-9]*' "$w/console.log" | cut -d= -f2 | tr '\n' ' ')" >> "$LOG"
        cp "$w/console.log" "gate/logs/nano-console-$name.log"
    else
        echo "    失败" >> "$LOG"; tail -3 /tmp/nano5-$short.log | sed 's/^/      /' >> "$LOG"
    fi
done
echo "=== 全部完成 $(date '+%F %T')" >> "$LOG"
