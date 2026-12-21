#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 杀卡住的 git ==="
pkill -9 -f "git reset --hard" 2>/dev/null
sleep 1
rm -f .git/index.lock
echo "=== reset ==="
git reset --hard 540013b 2>&1 | tail -2
echo "files=$(git ls-files | wc -l)"
git log --oneline -2
git status --short | head -5
