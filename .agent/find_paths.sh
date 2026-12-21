#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
ls
echo "--- npz ---"
find . -maxdepth 4 -name '*.npz' 2>/dev/null | head -5
echo "--- model-card paths ---"
python3 - <<'PY'
import json
d = json.load(open('data/nano/model-card.json'))
print("candidate:", d['candidate']['path'])
print("export:", d['deployment']['export']['path'])
PY
