#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-dbg
rm -f out-dbg/*
IDS=$(cat "$ROOT/.agent/vortex_out_ids.txt")
GS_DUMP_FROM=0 GS_DUMP_TO=0 GS_DUMP_NETS="$IDS" \
  ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  "$ROOT/.agent/vortex_trace_short.txt" out-dbg --check-from 3 > "$ROOT/.agent/gatesim_dump_c0.log" 2>&1
echo "rc=$?"
head -c 600 "$ROOT/.agent/gatesim_dump_c0.log"
echo
wc -l "$ROOT/.agent/gatesim_dump_c0.log"
