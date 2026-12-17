#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
echo "=== P&R netlist macros ==="
grep -c 'vortex_sp_32x1024_w4' gate/pnr/unit_full.v
echo "=== fix macro pins ==="
python3 .agent/fix_macro_pin_nc.py 2>&1 | tail -3
echo "=== compile gatesim program from P&R netlist ==="
LIB=$(ls $HOME/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
rm -rf gate/work/program-soc-pnr && mkdir -p gate/work/program-soc-pnr
timeout -k 10 3000 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" --netlist gate/pnr/unit_full_fixed.v --top sim \
  --out gate/work/program-soc-pnr --macro-model gate/models/vortex_sp_32x1024_w4.v \
  --init-list gate/soc/init_list.txt > gate/logs/gatesim-compile-soc-pnr.log 2>&1
echo "compile_rc=$?"
python3 - <<'EOF'
import json
d = json.load(open('gate/work/program-soc-pnr/summary.json'))
print('nets', d['nets'], 'elements', d['elements'], 'flops', d['flops'], 'macros', d['macros'], 'undriven', d['undriven_nets'])
EOF
echo "=== 20k replay on P&R netlist ==="
cd "$ROOT/gate" || exit 1
rm -rf out-soc20k-pnr && mkdir -p out-soc20k-pnr
timeout -k 10 600 "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-pnr/program.txt" \
  "$ROOT/gate/work/program-soc-pnr/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-soc20k-pnr --mismatch-log 5 2>&1 | tail -4
