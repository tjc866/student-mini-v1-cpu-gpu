#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
S=$ROOT/sources
D=$ROOT/sources/build/student-mini/cpu/first-case-ok/soc/gateware
LOG=$ROOT/gate/logs/soc-baseline-synth.log
cat > /tmp/soc_base.ys <<EOF
read_verilog -sv $S/build/vexriscv-profiles/VexRiscv_Full_4k.v
read_verilog -sv $S/shared/rtl/course_csr.sv
read_verilog -sv $S/shared/rtl/litex_wishbone_csr_bridge.sv
read_verilog -sv $S/shared/rtl/litex_descriptor_engine.sv
read_verilog -sv $S/shared/rtl/litex_native_dma_bridge.sv
read_verilog -sv $S/exercises/05-integration/05.01-ibex-accelerator/solution/rtl/accelerator_shell.sv
read_verilog -sv $S/shared/rtl/student_mini_native_dma_bridge.sv
read_verilog -sv $D/sim.v
hierarchy -top sim
synth -top sim -flatten -noabc
stat
EOF
timeout -k 10 3600 yosys /tmp/soc_base.ys > "$LOG" 2>&1
echo "yosys rc=$?"
grep -E "Number of cells|Number of wires|Number of memories|ERROR" "$LOG" | tail -8
