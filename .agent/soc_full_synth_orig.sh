#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LIB=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT" || exit 1
# (cut already prepared, do not regenerate)
cat > /tmp/orig_synth.ys <<'EOF'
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
select -add sim/data_mem_quad0
select -add sim/data_mem_quad1
select -add sim/data_mem_quad2
select -add sim/data_mem_quad3
select -add sim/sram
select -add sim/tag_mem
memory_libmap -lib /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/memlib.txt
select -clear
techmap -map /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/techmap_macro.v
select -clear
memory_map
opt
techmap
opt
dfflibmap -liberty LIBPATH
abc -liberty LIBPATH -fast
opt_clean
select -clear
tee -o /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/init.txt dump a:init
stat
write_verilog -siminit -noattr /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/soc_baseline_synth.v
EOF
sed -i "s|LIBPATH|$LIB|g" /tmp/orig_synth.ys
cd "$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware" || exit 1
timeout -k 10 3600 yosys /tmp/orig_synth.ys > "$ROOT/gate/logs/soc-synth-orig.log" 2>&1
echo "yosys rc=$?"
grep -aE 'Number of cells' "$ROOT/gate/logs/soc-synth-orig.log" | tail -1
grep -a 'vortex_sp_32x1024_w4' "$ROOT/gate/logs/soc-synth-orig.log" | tail -1
ls -l "$ROOT/gate/soc/soc_baseline_synth.v" | cut -c1-70
