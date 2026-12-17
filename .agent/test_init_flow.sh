#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 .agent/patch_gatesim_init.py
g++ -O2 -std=c++17 -o gate/work/gatesim sources/tools/gatesim/gatesim.cpp 2>&1 | tail -3
echo "gatesim build rc=$?"
LIB=$(ls $HOME/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
rm -rf gate/work/program-soc-orig2 && mkdir -p gate/work/program-soc-orig2
timeout -k 10 3000 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" --netlist gate/soc/soc_baseline_synth_clean.v --top sim \
  --out gate/work/program-soc-orig2 --macro-model gate/models/vortex_sp_32x1024_w4.v \
  --init-list gate/soc/init_list.txt > gate/logs/gatesim-compile-soc-orig2.log 2>&1
echo "compile_rc=$?"
grep -c '^S ' gate/work/program-soc-orig2/program.txt
rm -rf gate/out-soc20k-orig2 && mkdir -p gate/out-soc20k-orig2
cd "$ROOT/gate" || exit 1
timeout -k 10 600 "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-soc20k-orig2 --mismatch-log 5 2>&1 | tail -4
