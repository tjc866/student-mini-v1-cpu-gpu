#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 .agent/cut_dfi_feq.py
cat > /tmp/orig_flow.ys <<'EOF'
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/vexriscv-profiles/VexRiscv_Full_4k.v
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/course_csr.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/litex_wishbone_csr_bridge.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/litex_descriptor_engine.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/litex_native_dma_bridge.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/exercises/05-integration/05.01-ibex-accelerator/solution/rtl/accelerator_shell.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/student_mini_native_dma_bridge.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/sim_baseline_cut.v
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/macro_stub.v
hierarchy -top sim
proc
flatten
opt
memory_share -nosat
memory_dff
memory_collect
select -clear
select sim/VexRiscv.IBusCachedPlugin_cache.banks_0
select -add sim/VexRiscv.IBusCachedPlugin_cache.ways_0_tags
select -add sim/VexRiscv.dataCache_1.ways_0_data_symbol0
select -add sim/VexRiscv.dataCache_1.ways_0_data_symbol1
select -add sim/VexRiscv.dataCache_1.ways_0_data_symbol2
select -add sim/VexRiscv.dataCache_1.ways_0_data_symbol3
select -add sim/VexRiscv.dataCache_1.ways_0_tags
select -add sim/data_mem_grain0
select -add sim/data_mem_grain1
select -add sim/data_mem_grain2
select -add sim/data_mem_grain3
select -add sim/data_mem_grain4
select -add sim/data_mem_grain5
select -add sim/data_mem_grain6
select -add sim/data_mem_grain7
select -add sim/data_mem_grain8
select -add sim/data_mem_grain9
select -add sim/data_mem_grain10
select -add sim/data_mem_grain11
select -add sim/data_mem_grain12
select -add sim/data_mem_grain13
select -add sim/data_mem_grain14
select -add sim/data_mem_grain15
select -add sim/sram
select -add sim/tag_mem
memory_libmap -lib /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/memlib.txt
select -clear
write_rtlil /tmp/orig_libmap.il
techmap -map /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/techmap_macro.v
select -clear
stat
EOF
cd "$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware" || exit 1
timeout -k 10 1800 yosys /tmp/orig_flow.ys > "$ROOT/gate/logs/orig-flow.log" 2>&1
echo "rc=$?"
grep -a 'mapping memory' "$ROOT/gate/logs/orig-flow.log" | wc -l
grep -a 'using FF mapping' "$ROOT/gate/logs/orig-flow.log" | head -5
grep -a 'Number of cells' -A4 "$ROOT/gate/logs/orig-flow.log" | tail -8 | cut -c1-70
