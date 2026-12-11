#!/usr/bin/env bash
# 后台监控 OpenROAD 编译，每 60 秒把进度追加到 .agent/logs/progress.txt。
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
mkdir -p .agent/logs
P=.agent/logs/progress.txt
LOG=/tmp/openroad-main2.log
B=sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/src/openroad

echo "===== 监控开始 $(date '+%F %T') =====" >> "$P"
for i in $(seq 1 120); do
    pct=$(grep -o '\[ *[0-9]*%\]' "$LOG" 2>/dev/null | tail -1 | tr -d '[] ')
    last=$(tail -1 "$LOG" 2>/dev/null | cut -c1-80)
    if [ -f "$B" ]; then
        echo "$(date '+%T') $pct $last" >> "$P"
        echo "$(date '+%T') 二进制已生成: $(ls -l "$B")" >> "$P"
        echo "===== 完成 $(date '+%F %T') =====" >> "$P"
        exit 0
    fi
    if ! pgrep -f "make -j4 openroad" >/dev/null 2>&1; then
        echo "$(date '+%T') $pct $last" >> "$P"
        echo "$(date '+%T') make 已退出但无二进制，检查错误:" >> "$P"
        grep "error:" "$LOG" 2>/dev/null | tail -5 >> "$P"
        echo "===== 失败 $(date '+%F %T') =====" >> "$P"
        exit 1
    fi
    echo "$(date '+%T') $pct $last" >> "$P"
    sleep 60
done
echo "===== 超时结束 $(date '+%F %T') =====" >> "$P"
