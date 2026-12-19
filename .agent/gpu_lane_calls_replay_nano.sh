#!/usr/bin/env bash
# Replay the GPU NanoChat session's lane transactions on the lane RTL (tb) and the
# final post-route lane netlist (gate/unit-program-gpu-eni).
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/gpu-lane-calls-nano-replay.txt
: > "$LOG"
for lane in 0 1 2 3; do
  echo "=== lane $lane $(date '+%T') ===" | tee -a "$LOG"
  cd "$ROOT/gate/unit-tb-gpu" || exit 1
  timeout -k 10 900 obj_dir_gpu_calls/tb_lane_calls \
    "$ROOT/gate/logs/gpu_lane_calls_nano_${lane}.txt" \
    "$ROOT/gate/unit-tb-gpu/rtl_dump_calls_nano_${lane}.txt" > "$ROOT/gate/logs/tb-lane-calls-nano-${lane}.log" 2>&1
  echo "tb rc=$?" | tee -a "$LOG"
  tail -1 "$ROOT/gate/logs/tb-lane-calls-nano-${lane}.log" | tee -a "$LOG"
  python3 "$ROOT/gate/unit-tb-gpu/dump2trace_gpu.py" \
    "$ROOT/gate/unit-tb-gpu/rtl_dump_calls_nano_${lane}.txt" \
    "$ROOT/gate/logs/gpu_lane_calls_nano_${lane}.trace" | tee -a "$LOG"
  cd "$ROOT/gate" || exit 1
  rm -rf "out-gpu-calls-nano-${lane}"; mkdir -p "out-gpu-calls-nano-${lane}"
  timeout -k 10 900 "$ROOT/gate/work/gatesim" unit-program-gpu-eni/program.txt \
    unit-program-gpu-eni/saifmap.txt "logs/gpu_lane_calls_nano_${lane}.trace" \
    "out-gpu-calls-nano-${lane}" --check-from 1 --mismatch-log 20 2>&1 | tail -2 | tee -a "$LOG"
done
echo "ALL_DONE" >> "$LOG"
