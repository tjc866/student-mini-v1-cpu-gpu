#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/gpu-pipe-flow.txt
: > "$LOG"
RTL=$ROOT/sources/shared/rtl
LANE=$ROOT/sources/third_party/src/vortex/hw/rtl/core/w8a8_lane.sv
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib

echo "=== 1) 综合流水线版 w8a8_lane $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate/unit" || exit 1
cat > /tmp/glpipe.ys <<EOT
read_verilog -sv $LANE
read_verilog -sv $RTL/fp32_scale_check.sv
read_verilog -sv $RTL/int32_scale_to_q5_11_pipe.sv
read_verilog -sv $RTL/q22_requantize_int8_pipe.sv
hierarchy -top w8a8_lane
synth -top w8a8_lane -flatten -noabc
dfflibmap -liberty $LIB
abc -liberty $LIB -fast
opt_clean
stat
write_verilog -noattr $ROOT/gate/variants/w8a8_lane_pipe.v
EOT
timeout -k 10 1800 yosys /tmp/glpipe.ys > "$ROOT/gate/logs/gpu-synth-pipe.log" 2>&1
echo "synth rc=$?" | tee -a "$LOG"
grep -E "Number of cells" "$ROOT/gate/logs/gpu-synth-pipe.log" | tail -2 | tee -a "$LOG"
ls -lh "$ROOT/gate/variants/w8a8_lane_pipe.v" 2>/dev/null | tee -a "$LOG"

echo "=== 2) RTL dump（新延迟 19）$(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate/unit-tb-gpu" || exit 1
rm -rf obj_dir_gpupipe
timeout -k 10 900 verilator --cc --exe --build -Wno-fatal -Wno-lint \
  --top-module w8a8_lane -Mdir obj_dir_gpupipe -CFLAGS "-O2" \
  "$LANE" "$RTL/fp32_scale_check.sv" "$RTL/int32_scale_to_q5_11_pipe.sv" "$RTL/q22_requantize_int8_pipe.sv" \
  "$ROOT/gate/tb_lane.cpp" -o tb_lane > "$ROOT/gate/logs/verilate-lane-pipe.log" 2>&1
echo "verilate rc=$?" | tee -a "$LOG"
if [ -x obj_dir_gpupipe/tb_lane ]; then
  timeout -k 5 300 obj_dir_gpupipe/tb_lane 100 "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_pipe.txt"
  wc -l "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_pipe.txt" | tee -a "$LOG"
fi

echo "=== 3) 编译 gatesim 程序 $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate" || exit 1
rm -rf unit-program-gpu-pipe; mkdir -p unit-program-gpu-pipe
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
  --liberty "$LIB" --netlist "$ROOT/gate/variants/w8a8_lane_pipe.v" --top w8a8_lane \
  --out "$ROOT/gate/unit-program-gpu-pipe" > "$ROOT/gate/logs/unit-compile-gpu-pipe.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
tail -1 "$ROOT/gate/logs/unit-compile-gpu-pipe.log" | tee -a "$LOG"

echo "=== 4) 轨迹 + 回放 $(date '+%T') ===" | tee -a "$LOG"
python3 "$ROOT/gate/unit-tb-gpu/dump2trace_gpu.py" "$ROOT/gate/unit-tb-gpu/rtl_dump_gpu_pipe.txt" \
  "$ROOT/gate/unit-tb-gpu/unit_pipe.trace" | tee -a "$LOG"
rm -rf out-gpu-pipe; mkdir -p out-gpu-pipe
timeout -k 10 900 "$ROOT/gate/work/gatesim" unit-program-gpu-pipe/program.txt unit-program-gpu-pipe/saifmap.txt \
  unit-tb-gpu/unit_pipe.trace out-gpu-pipe 2>&1 | tail -2 | tee -a "$LOG"
