#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "--- session-export ---"
ls session-export-68a6affb 2>/dev/null | head -10
echo "--- npz (exclude third_party/.venv) ---"
find . -name '*.npz' -not -path './sources/third_party/*' -not -path './sources/.venv/*' 2>/dev/null | head -10
echo "--- candidate.json ---"
find . -name 'candidate.json' -not -path './sources/third_party/*' -not -path './sources/.venv/*' 2>/dev/null | head -5
echo "--- nano image ---"
find . -name 'image.bin' -not -path './sources/third_party/*' 2>/dev/null | head -5
