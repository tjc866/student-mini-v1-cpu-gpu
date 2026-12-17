#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 .agent/strip_soc_always.py
LIB=$(ls $HOME/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
rm -rf gate/work/program-soc-synth && mkdir -p gate/work/program-soc-synth
timeout -k 10 3000 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" --netlist gate/soc/soc_baseline_synth_clean.v --top sim \
  --out gate/work/program-soc-synth --macro-model gate/models/vortex_sp_32x1024_w4.v \
  > gate/logs/gatesim-compile-soc-synth.log 2>&1
echo "compile_rc=$?"
python3 - <<'EOF'
import json
d = json.load(open('gate/work/program-soc-synth/summary.json'))
print('nets', d['nets'], 'elements', d['elements'], 'flops', d['flops'], 'macros', d['macros'], 'undriven', d['undriven_nets'])
EOF
rm -rf gate/out-soc20k-synth && mkdir -p gate/out-soc20k-synth
cd "$ROOT/gate" || exit 1
timeout -k 10 600 "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-synth/program.txt" \
  "$ROOT/gate/work/program-soc-synth/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  "$ROOT/gate/out-soc20k-synth" --mismatch-log 5 2>&1 | tail -4
