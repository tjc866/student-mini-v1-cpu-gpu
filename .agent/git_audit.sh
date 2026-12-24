#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "tracked gate/logs: $(git ls-files gate/logs | wc -l)"
echo "tracked .agent: $(git ls-files .agent | wc -l)"
echo "tracked gate/out-*: $(git ls-files 'gate/out-*' | wc -l)"
echo "tracked gate: $(git ls-files gate | wc -l)"
echo "tracked sources/scripts: $(git ls-files sources/scripts | wc -l)"
echo "tracked sources: $(git ls-files sources | wc -l)"
echo "--- gatesim.json on disk: $(ls gate/out-*/gatesim.json | wc -l) tracked: $(git ls-files 'gate/out-*/gatesim.json' | wc -l)"
echo "--- untracked dirs top:"
git status --porcelain | grep '^??' | head -40
echo "--- modified tracked:"
git status --porcelain | grep '^ M' | head -20
