#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
pgrep -af "git " | head -5
rm -f .git/index.lock
git reset --hard 540013b 2>&1 | tail -3
echo "files=$(git ls-files | wc -l)"
git log --oneline -2
