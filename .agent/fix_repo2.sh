#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 进程 ==="
pgrep -af "git " | head -10
pgrep -af "agent_run.sh" | head -10
echo "=== kill 掉所有 git / watcher ==="
pkill -9 -f "git " 2>/dev/null
pkill -9 -f "agent_run.sh" 2>/dev/null
sleep 2
rm -f .git/index.lock .git/index
echo "=== reset --hard 540013b ==="
git reset --hard 540013b 2>&1 | tail -3
echo "files=$(git ls-files | wc -l)"
git log --oneline -2
echo "=== 重启一个 watcher ==="
(nohup bash agent_run.sh > .agent/watcher.log 2>&1 &)
sleep 2
pgrep -af agent_run.sh | head -3
