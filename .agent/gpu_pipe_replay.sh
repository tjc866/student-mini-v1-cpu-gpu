#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/gpu-pipe-replay.txt
: > "$LOG"
RTL=$ROOT/sources/shared/rtl
LANE=$ROOT/sources/third_party/src/vortex/hw/rtl/core/w8a8_lane.sv
echo "=== RTL dump (含 warmup) $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate/unit-tb-gpu" || exit 1
rm -rf obj_dir_gpupipe
timeout -k 10 900 verilator --cc --exe --build -Wno-fatal -Wno-lint \
  --top-module w8a8_lane -Mdir obj_dir_gpupipe -CFLAGS "-O2" \
  "$LANE" "$RTL/fp32_scale_check.sv" "$RTL/int32_scale_to_q5_11_pipe.sv" "$RTL/q22_requantize_int8_pipe.sv" \
  "$ROOT/gate/tb_lane.cpp" -o tb_lane > "$ROOT/gate/logs/verilate-lane-pipe.log" 2>&1
echo "verilate rc=$?" | tee -a "$LOG"
timeout -k 5 300 obj_dir_gpupipe/tb_lane 100 "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_pipe.txt"
wc -l "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_pipe.txt" | tee -a "$LOG"
python3 "$ROOT/gate/unit-tb-gpu/dump2trace_gpu.py" "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_pipe.txt" \
  "$ROOT/gate/unit-tb-gpu/unit_pipe.trace" | tee -a "$LOG"
cd "$ROOT/gate" || exit 1
rm -rf out-gpu-pipe-routed3; mkdir -p out-gpu-pipe-routed3
timeout -k 10 900 "$ROOT/gate/work/gatesim" unit-program-gpu-pipe-routed/program.txt \
  unit-program-gpu-pipe-routed/saifmap.txt unit-tb-gpu/unit_pipe.trace out-gpu-pipe-routed3 --mismatch-log 20 2>&1 | tail -2 | tee -a "$LOG"
