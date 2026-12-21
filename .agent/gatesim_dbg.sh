#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
g++ -O2 -std=c++17 -o gate/work/gatesim sources/tools/gatesim/gatesim.cpp 2>&1 | tail -5
echo "build rc=$?"
cd "$ROOT/gate" || exit 1
rm -rf out-dbg; mkdir -p out-dbg
GS_DUMP_CYCLE=950 GS_DUMP_NETS="6688,117,2802,6231,1888,1883" \
  timeout 600 ./work/gatesim unit-program-pipe5syn/program.txt unit-program-pipe5syn/saifmap.txt \
  vecmmio_pipe2.trace out-dbg --mismatch-log 2 2>&1 | grep -E "DUMP|cycles=" | head -5
