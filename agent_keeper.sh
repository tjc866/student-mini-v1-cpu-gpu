#!/usr/bin/env bash
# 自愈守护：crontab 每 5 分钟跑一次。
#   1) 杀掉卡死的 cmake/make（超过 30 分钟的）
#   2) watcher 不在就重启
# 这样 Agent 不需要人干预就能一直推进。
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 0
mkdir -p .agent/logs
LOG=.agent/logs/keeper.log

stamp() { date '+%F %T'; }

# 1) 杀超时的构建进程（cmake/make 跑超过 30 分钟视为卡死）
now=$(date +%s)
for pat in "cmake -S" "make -j6 openroad" "make -j4 openroad" "obj_dir/Vsim" "yosys -p" "yosys-abc" "student_mini_gatesim"; do
    while read -r pid; do
        [ -z "$pid" ] && continue
        et=$(ps -o etimes= -p "$pid" 2>/dev/null | tr -d ' ')
        if [ -n "${et:-}" ] && [ "$et" -gt 1800 ]; then
            kill -9 "$pid" 2>/dev/null
            echo "$(stamp) 杀掉卡死进程 pid=$pid (${et}s) $pat" >> "$LOG"
        fi
    done < <(pgrep -f "$pat" 2>/dev/null)
done

# 2) watcher 不在就重启
if ! pgrep -f "agent_run.sh" >/dev/null 2>&1; then
    nohup bash agent_run.sh > .agent/watcher.log 2>&1 &
    echo "$(stamp) watcher 已重启 pid=$!" >> "$LOG"
fi
