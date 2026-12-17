#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
D=$ROOT/sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/gateware
S=$ROOT/sources
cat > /tmp/soc_probe.ys <<EOF
read_verilog -sv $S/build/vexriscv-profiles/VexRiscv_Full_4k.v
read_verilog -sv $S/shared/rtl/course_csr.sv
read_verilog -sv $S/shared/rtl/litex_wishbone_csr_bridge.sv
read_verilog -sv $S/shared/rtl/litex_descriptor_engine.sv
read_verilog -sv $S/shared/rtl/litex_native_dma_bridge.sv
read_verilog -sv $S/exercises/05-integration/05.01-ibex-accelerator/solution/rtl/accelerator_shell.sv
read_verilog -sv $S/shared/rtl/student_mini_native_dma_bridge.sv
read_verilog -sv $S/shared/rtl/w8a8_mmio.sv
read_verilog -sv $S/shared/rtl/int32_scale_to_q5_11.sv
read_verilog -sv $S/shared/rtl/fp32_scale_check.sv
read_verilog -sv $S/shared/rtl/q22_requantize_int8.sv
read_verilog -sv $S/shared/rtl/int32_scale_to_q5_11_pipe.sv
read_verilog -sv $S/shared/rtl/q22_requantize_int8_pipe.sv
read_verilog -sv $D/sim.v
hierarchy -top sim
stat
EOF
timeout -k 10 1800 yosys /tmp/soc_probe.ys > "$ROOT/gate/logs/soc-yosys-probe.log" 2>&1
echo "yosys rc=$?"
tail -3 "$ROOT/gate/logs/soc-yosys-probe.log"
grep -E "Number of cells|ERROR|Warning: .*not" "$ROOT/gate/logs/soc-yosys-probe.log" | tail -5
