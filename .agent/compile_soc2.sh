#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "NC in fixed: $(grep -c '_NC' gate/pnr/unit_full_fixed.v)"
echo "NC in pnr:   $(grep -c '_NC' gate/pnr/unit_full.v)"
LIB=$(ls $HOME/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
rm -rf gate/work/program-soc2 && mkdir -p gate/work/program-soc2
timeout -k 10 3000 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" --netlist gate/pnr/unit_full_fixed.v --top sim \
  --out gate/work/program-soc2 --macro-model gate/models/vortex_sp_32x1024_w4.v \
  > gate/logs/gatesim-compile-soc2.log 2>&1
echo "compile_rc=$?"
python3 - <<'EOF'
import json
d = json.load(open('gate/work/program-soc2/summary.json'))
print('nets', d['nets'], 'elements', d['elements'], 'flops', d['flops'], 'macros', d['macros'], 'undriven', d['undriven_nets'])
print('undriven sample:', d['undriven_examples'][:6])
EOF
