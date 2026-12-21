#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-pipei2; mkdir -p out-pipei2
"$ROOT/gate/work/gatesim" "$ROOT/gate/unit-program-pipei/program.txt" \
    "$ROOT/gate/unit-program-pipei/saifmap.txt" "$ROOT/gate/vecmmio_pipe2.trace" \
    "$ROOT/gate/out-pipei2" --mismatch-log 3 2>&1 | tail -2
echo "--- mismatch.log ---"
head -3 out-pipei2/mismatch.log 2>/dev/null
