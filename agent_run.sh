#!/usr/bin/env bash
# Agent 命令守护：轮询 .agent/queue/*.sh，执行后把输出写到同名 .out，再把脚本移到 done/。
#
# 启动（只需一次，后台常驻）：
#   cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
#   nohup bash agent_run.sh > .agent/watcher.log 2>&1 &
#
# 停止：pkill -f agent_run.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
Q="$ROOT/.agent/queue"
D="$ROOT/.agent/done"
LOG="$ROOT/.agent/watcher.log"

mkdir -p "$Q" "$D"
echo "[watcher] 启动 $(date '+%F %T')  queue=$Q"

while true; do
    shopt -s nullglob
    for f in "$Q"/*.sh; do
        base=$(basename "$f" .sh)
        out="$Q/$base.out"
        # 去掉 Windows 换行，避免 bash 报 $'\r' 错误
        sed -i 's/\r$//' "$f" 2>/dev/null
        {
            echo "=== start $base $(date '+%F %T') ==="
            echo "=== pwd: $ROOT ==="
        } > "$out"
        # 每个任务都套硬超时：卡死最多占 40 分钟，队列必然往下走
        timeout -k 10 2400 bash "$f" >> "$out" 2>&1
        rc=$?
        echo "=== end $base rc=$rc $(date '+%F %T') ===" >> "$out"
        mv "$f" "$D/$base.sh"
        echo "[watcher] 完成 $base rc=$rc $(date '+%T')"
    done
    sleep 2
done
