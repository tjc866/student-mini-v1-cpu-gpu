#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LIB=$ROOT/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
cd "$ROOT" || exit 1
rm -rf gate/work/program-vortex
time timeout -k 10 7200 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" \
  --netlist gate/pnr/vortex_ramfull_routed_fix.v \
  --top Vortex \
  --macro-model gate/models/vortex_ram_models.v \
  --out gate/work/program-vortex > gate/logs/vortex-gatesim-compile.log 2>&1
echo "compile rc=$?"
tail -5 gate/logs/vortex-gatesim-compile.log
cat gate/work/program-vortex/summary.json 2>/dev/null | head -c 600
