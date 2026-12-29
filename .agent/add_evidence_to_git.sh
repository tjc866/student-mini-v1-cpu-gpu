#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
git add -f gate/out-*/gatesim.json 2>/dev/null
git add -f gate/out-*/summary.json 2>/dev/null
find gate/logs -maxdepth 1 -type f -size -3000k -exec git add -f {} + 2>/dev/null
git add -f gate/logs/nano-q 2>/dev/null
git add -f gate/fullchip 2>/dev/null
git add -f cpu/model/build/verilator_tb.log 2>/dev/null
git add -f .agent/collect_cited_paths.py .agent/cited_summary.py .agent/make_deliverable_yangcheng.py .agent/git_audit.sh 2>/dev/null
git add -u 2>/dev/null
echo "staged: $(git diff --cached --name-only | wc -l) files"
git diff --cached --stat | tail -2
git commit -q -m "把门级/物理证据补进仓库: gatesim.json×71、gate/logs 小日志、gate/fullchip 宏模型、.agent 脚本（之前被 .gitignore 挡在门外，报告引用的路径在 GitHub 上看不到）"
git log --oneline -1
echo "unpushed: $(git log --oneline origin/main..HEAD | wc -l)"
