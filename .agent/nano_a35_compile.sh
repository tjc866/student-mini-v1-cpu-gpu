#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
LIB=$(ls "$HOME"/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
rm -rf gate/work/program-nano && mkdir -p gate/work/program-nano
timeout -k 10 3000 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" --netlist gate/pnr/unit_nano_fixed.v --top sim \
  --out gate/work/program-nano --macro-model gate/models/vortex_sp_32x1024_w4.v \
  --init-list gate/soc/init_list_nano.txt > gate/logs/gatesim-compile-nano.log 2>&1
echo "compile_rc=$?"
tail -2 gate/logs/gatesim-compile-nano.log
python3 - <<'EOF'
import json
d = json.load(open('gate/work/program-nano/summary.json'))
print('nets', d['nets'], 'elements', d['elements'], 'flops', d['flops'], 'macros', d['macros'], 'undriven', d['undriven_nets'])
EOF
