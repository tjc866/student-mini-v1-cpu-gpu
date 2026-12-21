#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== kill watchers + git ==="
pkill -9 -f "agent_run.sh" 2>/dev/null
pkill -9 -f "git " 2>/dev/null
sleep 2
rm -f .git/index.lock
echo "=== reset --mixed 540013b（不动工作区）==="
git reset --mixed 540013b 2>&1 | tail -3
echo "files=$(git ls-files | wc -l)"
git log --oneline -1
echo "=== 工作区相对 540013b 的改动 ==="
git status --short | head -20
