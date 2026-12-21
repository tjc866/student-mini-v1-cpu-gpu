#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-mm; mkdir -p out-mm
timeout -k 10 3600 "$ROOT/gate/work/gatesim" "$ROOT/gate/unit-program-pipe5syn/program.txt" \
    "$ROOT/gate/unit-program-pipe5syn/saifmap.txt" "$ROOT/gate/vecmmio_pipe2.trace" \
    "$ROOT/gate/out-mm" --mismatch-log 5 2>&1 | tail -20
echo "--- out dir ---"
ls "$ROOT/gate/out-mm"
