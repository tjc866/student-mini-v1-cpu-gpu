#!/usr/bin/env bash
# 试：write_verilog -noexpr，看 gatesim 的 undriven 是否归零（怀疑是解析问题）
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/noexpr-test.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
RTL=$ROOT/sources/shared/rtl

cat > "$ROOT/gate/unit/w8a8_mmio_noexpr.ys" <<EOT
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
write_verilog -noattr -noexpr $ROOT/gate/unit/w8a8_mmio_noexpr.v
EOT
cd "$ROOT/gate/unit" || exit 1
timeout -k 10 900 yosys "$ROOT/gate/unit/w8a8_mmio_noexpr.ys" > "$ROOT/gate/logs/noexpr-synth.log" 2>&1
echo "synth rc=$?" | tee -a "$LOG"
grep -c "^  assign" "$ROOT/gate/unit/w8a8_mmio_noexpr.v" | tee -a "$LOG"
cd "$ROOT/gate" || exit 1
rm -rf prog-noexpr; mkdir -p prog-noexpr
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
    --liberty "$LIB" --netlist "$ROOT/gate/unit/w8a8_mmio_noexpr.v" --top w8a8_mmio \
    --out "$ROOT/gate/prog-noexpr" 2>&1 | tail -2 | tee -a "$LOG"
rm -rf out-noexpr; mkdir -p out-noexpr
"$ROOT/gate/work/gatesim" prog-noexpr/program.txt prog-noexpr/saifmap.txt vecmmio_pipe2.trace out-noexpr 2>&1 | tail -2 | tee -a "$LOG"
