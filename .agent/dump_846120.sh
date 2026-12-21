#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-dbg2; rm -f out-dbg2/*
GS_DUMP_FROM=0 GS_DUMP_TO=1 GS_DUMP_NETS="846120,538613,61273" \
  ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  "$ROOT/.agent/vortex_trace0_short.txt" out-dbg2 --check-from 3 > "$ROOT/.agent/gatesim_dump_846120.log" 2>&1
cat "$ROOT/.agent/gatesim_dump_846120.log"
