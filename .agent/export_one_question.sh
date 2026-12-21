#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
CAND=$ROOT/sources/build/student-mini/native-nano/876398eac822028468e275044f350988a847429d5c3a2f3aed2be1e74ca47572/candidate.json
python3 sources/scripts/export_student_mini_native_image.py --candidate "$CAND" --question "$1"
