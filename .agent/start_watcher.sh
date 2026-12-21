#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
pkill -f agent_run.sh 2>/dev/null
sleep 1
nohup setsid bash agent_run.sh > .agent/watcher.log 2>&1 &
sleep 2
echo "watchers:"
pgrep -af agent_run.sh | head -3
echo "queue:"
ls .agent/queue/*.sh 2>/dev/null | head -3
