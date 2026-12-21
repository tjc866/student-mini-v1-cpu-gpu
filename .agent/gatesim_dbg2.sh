#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
rm -rf out-dbg2; mkdir -p out-dbg2
GS_DUMP_CYCLE=7307 \
GS_DUMP_NETS="6686,6786,17985,18015,7488,7567,6884,6936,16993,17030,16992,9952,8352,8370,137" \
  timeout 600 ./work/gatesim unit-program-pipe5syn/program.txt unit-program-pipe5syn/saifmap.txt \
  vecmmio_pipe2.trace out-dbg2 2>&1 | grep -E "DUMP|cycles=" | head -3
echo "--- 顺便看 7284（写入后几拍）---"
GS_DUMP_CYCLE=7284 \
GS_DUMP_NETS="6686,6786,17985,18015,7488,7567,6884,6936,16993,17030,16992,9952,8352,8370,137" \
  timeout 600 ./work/gatesim unit-program-pipe5syn/program.txt unit-program-pipe5syn/saifmap.txt \
  vecmmio_pipe2.trace out-dbg2 2>&1 | grep -E "DUMP" | head -2
