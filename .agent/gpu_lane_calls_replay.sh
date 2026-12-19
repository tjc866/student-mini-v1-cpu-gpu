#!/usr/bin/env bash
# Replay the 1000-question GPU lane transactions (per lane) through the lane RTL (tb)
# and the final post-route lane netlist (gate/unit-program-gpu-eni), then gatesim-compare.
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
CORERTL=$VX/hw/rtl/core
LOG=$ROOT/gate/logs/gpu-lane-calls-replay.txt
: > "$LOG"

echo "=== 1) verilate tb_lane_calls $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate/unit-tb-gpu" || exit 1
rm -rf obj_dir_gpu_calls
timeout -k 10 900 verilator --cc --exe --build -Wno-fatal -Wno-lint \
  --top-module w8a8_lane -Mdir obj_dir_gpu_calls -CFLAGS "-O2" \
  "$CORERTL/w8a8_lane.sv" "$CORERTL/fp32_scale_check.sv" \
  "$CORERTL/int32_scale_to_q5_11_pipe.sv" "$CORERTL/q22_requantize_int8_pipe.sv" \
  "$ROOT/gate/tb_lane_calls.cpp" -o tb_lane_calls > "$ROOT/gate/logs/verilate-lane-calls.log" 2>&1
echo "verilate rc=$?" | tee -a "$LOG"

for lane in 0 1 2 3; do
  echo "=== lane $lane $(date '+%T') ===" | tee -a "$LOG"
  cd "$ROOT/gate/unit-tb-gpu" || exit 1
  timeout -k 10 900 obj_dir_gpu_calls/tb_lane_calls \
    "$ROOT/gate/logs/gpu_lane_calls_${lane}.txt" \
    "$ROOT/gate/unit-tb-gpu/rtl_dump_calls_${lane}.txt" > "$ROOT/gate/logs/tb-lane-calls-${lane}.log" 2>&1
  echo "tb rc=$?" | tee -a "$LOG"
  tail -1 "$ROOT/gate/logs/tb-lane-calls-${lane}.log" | tee -a "$LOG"
  python3 "$ROOT/gate/unit-tb-gpu/dump2trace_gpu.py" \
    "$ROOT/gate/unit-tb-gpu/rtl_dump_calls_${lane}.txt" \
    "$ROOT/gate/logs/gpu_lane_calls_${lane}.trace" | tee -a "$LOG"
  cd "$ROOT/gate" || exit 1
  rm -rf "out-gpu-calls-${lane}"; mkdir -p "out-gpu-calls-${lane}"
  timeout -k 10 900 "$ROOT/gate/work/gatesim" unit-program-gpu-eni/program.txt \
    unit-program-gpu-eni/saifmap.txt "logs/gpu_lane_calls_${lane}.trace" \
    "out-gpu-calls-${lane}" --check-from 1 --mismatch-log 20 2>&1 | tail -2 | tee -a "$LOG"
done
echo "ALL_DONE" >> "$LOG"
