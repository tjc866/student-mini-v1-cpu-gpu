#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/gpu-pipe-gate-routed.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT/gate" || exit 1
rm -rf unit-program-gpu-pipe-routed; mkdir -p unit-program-gpu-pipe-routed
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
  --liberty "$LIB" --netlist "$ROOT/gate/pnr/unit_gpupipe.v" --top w8a8_lane \
  --out "$ROOT/gate/unit-program-gpu-pipe-routed" > "$ROOT/gate/logs/unit-compile-gpu-pipe-routed.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
tail -1 "$ROOT/gate/logs/unit-compile-gpu-pipe-routed.log" | tee -a "$LOG"
rm -rf out-gpu-pipe-routed; mkdir -p out-gpu-pipe-routed
timeout -k 10 900 "$ROOT/gate/work/gatesim" unit-program-gpu-pipe-routed/program.txt \
  unit-program-gpu-pipe-routed/saifmap.txt unit-tb-gpu/unit_pipe.trace out-gpu-pipe-routed 2>&1 | tail -2 | tee -a "$LOG"
