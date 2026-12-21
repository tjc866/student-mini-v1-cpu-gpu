#!/usr/bin/env bash
# 综合 w8a8_mmio（流水线版）→ gatesim 比对
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/fix-wr-verify2.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
RTL=$ROOT/sources/shared/rtl

cat > "$ROOT/gate/unit/w8a8_mmio_pipe.ys" <<EOT
read_verilog -sv $RTL/w8a8_mmio.sv
read_verilog -sv $RTL/q22_requantize_int8_pipe.sv
read_verilog -sv $RTL/int32_scale_to_q5_11_pipe.sv
read_verilog -sv $RTL/fp32_scale_check.sv
hierarchy -top w8a8_mmio
synth -top w8a8_mmio -flatten -noabc
dfflibmap -liberty $LIB
abc -liberty $LIB -fast
opt_clean
hilomap -hicell sky130_fd_sc_hd__conb_1 HI -locell sky130_fd_sc_hd__conb_1 LO
opt_clean
stat
write_verilog -noattr $ROOT/gate/unit/w8a8_mmio_pipe5.v
EOT

echo "=== 综合 $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate/unit" || exit 1
timeout -k 10 900 yosys "$ROOT/gate/unit/w8a8_mmio_pipe.ys" > "$ROOT/gate/logs/pipe5-synth.log" 2>&1
echo "synth rc=$?" | tee -a "$LOG"
grep -E "Number of cells" "$ROOT/gate/logs/pipe5-synth.log" | tail -2 | tee -a "$LOG"
grep -iE "ERROR" "$ROOT/gate/logs/pipe5-synth.log" | tail -3 | tee -a "$LOG"

echo "=== gatesim 比对 $(date '+%T') ===" | tee -a "$LOG"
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
