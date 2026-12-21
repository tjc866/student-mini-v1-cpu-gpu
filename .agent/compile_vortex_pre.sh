#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LIB=$ROOT/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
cd "$ROOT" || exit 1
rm -rf gate/work/program-vortex-pre
timeout -k 10 3600 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" --netlist gate/pnr/vortex_ramfull.v --top Vortex \
  --macro-model gate/models/vortex_ram_models.v \
  --out gate/work/program-vortex-pre > gate/logs/vortex-gatesim-compile-pre.log 2>&1
echo "compile pre rc=$?"
head -c 300 gate/work/program-vortex-pre/summary.json
echo
# replay the short trace with dump on the pre-route netlist
cd "$ROOT/gate" || exit 1
mkdir -p out-dbg-pre; rm -f out-dbg-pre/*
IDS=$(cat "$ROOT/.agent/vortex_out_ids.txt")
GS_DUMP_FROM=0 GS_DUMP_TO=0 GS_DUMP_NETS="$IDS" \
  ./work/gatesim3 work/program-vortex-pre/program.txt work/program-vortex-pre/saifmap.txt \
  "$ROOT/.agent/vortex_trace_short.txt" out-dbg-pre --check-from 3 > "$ROOT/.agent/gatesim_dump_pre.log" 2>&1
echo "replay pre rc=$?"
head -c 400 "$ROOT/.agent/gatesim_dump_pre.log"
echo
