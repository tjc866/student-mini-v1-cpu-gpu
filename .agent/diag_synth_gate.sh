#!/usr/bin/env bash
# 诊断：用综合后网表（未 P&R）跑同一批轨迹，看失配在不在。
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/diag-synth-gate.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT/gate" || exit 1
rm -rf unit-program-pipe5syn; mkdir -p unit-program-pipe5syn
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
    --liberty "$LIB" --netlist "$ROOT/gate/unit/w8a8_mmio_pipe5.v" --top w8a8_mmio \
    --out "$ROOT/gate/unit-program-pipe5syn" > "$ROOT/gate/logs/unit-compile-pipe5syn.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
rm -rf "$ROOT/gate/out-pipe5syn"; mkdir -p "$ROOT/gate/out-pipe5syn"
timeout -k 10 3600 "$ROOT/gate/work/gatesim" "$ROOT/gate/unit-program-pipe5syn/program.txt" \
    "$ROOT/gate/unit-program-pipe5syn/saifmap.txt" "$ROOT/gate/vecmmio_pipe2.trace" \
    "$ROOT/gate/out-pipe5syn" > "$ROOT/gate/logs/diag-synth-gate-replay.log" 2>&1
echo "replay rc=$?" | tee -a "$LOG"
tail -1 "$ROOT/gate/logs/diag-synth-gate-replay.log" | tee -a "$LOG"
