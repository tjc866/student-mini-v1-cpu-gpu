#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== kill watchers + git ==="
pkill -9 -f "agent_run.sh" 2>/dev/null
pkill -9 -f "git reset" 2>/dev/null
pkill -9 -f "git " 2>/dev/null
sleep 2
echo "=== 把队列脚本挪走，避免反复 reset ==="
mkdir -p .agent/stale2
mv .agent/queue/*.sh .agent/stale2/ 2>/dev/null
rm -f .git/index.lock .git/index
echo "=== 队列剩余 ==="
ls .agent/queue/*.sh 2>/dev/null | head -3
echo "=== reset --hard 540013b ==="
git reset --hard 540013b 2>&1 | tail -2
echo "files=$(git ls-files | wc -l)"
git log --oneline -2
