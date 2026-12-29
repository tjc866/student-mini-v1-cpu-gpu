#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
find gate/out-* -maxdepth 1 -type f -name '*.log' -size -200k -exec git add -f {} + 2>/dev/null
find gate/out-* -maxdepth 1 -type f -name 'log*' -size -200k -exec git add -f {} + 2>/dev/null
git add -f gate/logs/gatesim-full-pnr.log 2>/dev/null
git add -u 2>/dev/null
echo "staged: $(git diff --cached --name-only | wc -l)"
git commit -q -m "补：out-* 下的小文本输出（mismatch.log/log*）与更新过的 gatesim-full-pnr.log"
git log --oneline -1
echo "unpushed: $(git log --oneline origin/main..HEAD | wc -l)"
