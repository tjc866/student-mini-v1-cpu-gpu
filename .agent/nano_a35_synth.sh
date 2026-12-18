#!/usr/bin/env bash
# A3.5: synthesize the NanoChat ("native-cpu") SoC cut (sim_nano_cut.v) to a sky130hd netlist.
# Same flow as soc_full_synth_orig.sh, plus the w8a8 RTL files that the nano build includes.
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LIB=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT" || exit 1
cat > /tmp/nano_synth.ys <<'EOF'
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/vexriscv-profiles/VexRiscv_Full_4k.v
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/course_csr.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/litex_wishbone_csr_bridge.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/litex_descriptor_engine.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/litex_native_dma_bridge.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/exercises/05-integration/05.01-ibex-accelerator/solution/rtl/accelerator_shell.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/student_mini_native_dma_bridge.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/w8a8_mmio.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/int32_scale_to_q5_11.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/fp32_scale_check.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/q22_requantize_int8.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/int32_scale_to_q5_11_pipe.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/q22_requantize_int8_pipe.sv
read_verilog -sv /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/sim_nano_cut.v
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
tee -o /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/init_nano.txt dump a:init
stat
write_verilog -siminit -noattr /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/soc_nano_synth.v
EOF
sed -i "s|LIBPATH|$LIB|g" /tmp/nano_synth.ys
cd "$ROOT/sources/build/student-mini/native-cpu/679de991edd2ae265faea71960dd9d2e6db30c855be7363fa19f84d803999998/soc/gateware" || exit 1
timeout -k 10 3600 yosys /tmp/nano_synth.ys > "$ROOT/gate/logs/soc-nano-synth.log" 2>&1
echo "yosys rc=$?"
grep -aE 'Number of cells' "$ROOT/gate/logs/soc-nano-synth.log" | tail -1
grep -a 'vortex_sp_32x1024_w4' "$ROOT/gate/logs/soc-nano-synth.log" | tail -1
ls -l "$ROOT/gate/soc/soc_nano_synth.v" 2>/dev/null | cut -c1-70
