#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/final-gate-check.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT/gate" || exit 1
rm -rf unit-program-final2; mkdir -p unit-program-final2
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
    --liberty "$LIB" --netlist "$ROOT/gate/pnr/unit_pipe5i.v" --top w8a8_mmio \
    --out "$ROOT/gate/unit-program-final2" > "$ROOT/gate/logs/final2-compile.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
tail -1 "$ROOT/gate/logs/final2-compile.log" | tee -a "$LOG"
rm -rf out-final2; mkdir -p out-final2
timeout -k 10 1200 "$ROOT/gate/work/gatesim" unit-program-final2/program.txt unit-program-final2/saifmap.txt \
    vecmmio_pipe2.trace out-final2 2>&1 | tail -2 | tee -a "$LOG"
