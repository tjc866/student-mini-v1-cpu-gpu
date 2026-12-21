#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
CORERTL=$VX/hw/rtl/core
LOG=$ROOT/gate/logs/gpu-pipe-eni-gate.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT/gate" || exit 1

echo "=== 1) gatesim compile (routed en_i netlist) $(date '+%T') ===" | tee -a "$LOG"
rm -rf unit-program-gpu-eni; mkdir -p unit-program-gpu-eni
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
  --liberty "$LIB" --netlist "$ROOT/gate/pnr/unit_gpupipe.v" --top w8a8_lane \
  --out "$ROOT/gate/unit-program-gpu-eni" > "$ROOT/gate/logs/unit-compile-gpu-eni.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
tail -1 "$ROOT/gate/logs/unit-compile-gpu-eni.log" | tee -a "$LOG"

echo "=== 2) RTL dump（vortex pipe 副本带 en_i）$(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate/unit-tb-gpu" || exit 1
rm -rf obj_dir_gpu_eni
timeout -k 10 900 verilator --cc --exe --build -Wno-fatal -Wno-lint \
  --top-module w8a8_lane -Mdir obj_dir_gpu_eni -CFLAGS "-O2" \
  "$CORERTL/w8a8_lane.sv" "$CORERTL/fp32_scale_check.sv" \
  "$CORERTL/int32_scale_to_q5_11_pipe.sv" "$CORERTL/q22_requantize_int8_pipe.sv" \
  "$ROOT/gate/tb_lane.cpp" -o tb_lane > "$ROOT/gate/logs/verilate-lane-eni.log" 2>&1
echo "verilate rc=$?" | tee -a "$LOG"
timeout -k 5 300 obj_dir_gpu_eni/tb_lane 100 "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_eni.txt"
python3 "$ROOT/gate/unit-tb-gpu/dump2trace_gpu.py" "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_eni.txt" \
  "$ROOT/gate/unit-tb-gpu/unit_eni.trace" | tee -a "$LOG"

echo "=== 3) gatesim 回放 $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate" || exit 1
rm -rf out-gpu-eni; mkdir -p out-gpu-eni
timeout -k 10 900 "$ROOT/gate/work/gatesim" unit-program-gpu-eni/program.txt \
  unit-program-gpu-eni/saifmap.txt unit-tb-gpu/unit_eni.trace out-gpu-eni \
  --check-from 1 --mismatch-log 20 2>&1 | tail -2 | tee -a "$LOG"
