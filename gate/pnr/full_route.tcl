read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/merged.lef
read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_sp_32x1024_w4_grid.lef
read_liberty /home/TJC/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
read_liberty /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_sp_32x1024_w4_typ.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/soc_baseline_synth_clean.v
link_design sim

set __blk [ord::get_db_block]
foreach nm {one_ zero_} {
  set __n [$__blk findNet $nm]
  if {$__n != "NULL"} { $__n setSigType SIGNAL }
}

initialize_floorplan -die_area {0 0 5200 4600} -core_area {20 20 5180 4580} -site unithd
make_tracks

# 18 SRAM macros: 3 rows x 6 columns (754.56 x 1080 each)
place_macro -macro_name {VexRiscv.IBusCachedPlugin_cache.banks_0.0.0.u_macro} -location [list 107.17 422.84] -orientation R0
place_macro -macro_name {VexRiscv.IBusCachedPlugin_cache.ways_0_tags.0.0.u_macro} -location [list 967.37 422.84] -orientation R0
place_macro -macro_name {VexRiscv.dataCache_1.ways_0_data_symbol0.0.0.u_macro} -location [list 1827.57 422.84] -orientation R0
place_macro -macro_name {VexRiscv.dataCache_1.ways_0_data_symbol1.0.0.u_macro} -location [list 2687.77 422.84] -orientation R0
place_macro -macro_name {VexRiscv.dataCache_1.ways_0_data_symbol2.0.0.u_macro} -location [list 3547.97 422.84] -orientation R0
place_macro -macro_name {VexRiscv.dataCache_1.ways_0_data_symbol3.0.0.u_macro} -location [list 4408.17 422.84] -orientation R0
place_macro -macro_name {VexRiscv.dataCache_1.ways_0_tags.0.0.u_macro} -location [list 107.17 1814.80] -orientation R0
place_macro -macro_name {data_mem_quad0.0.0.u_macro} -location [list 967.37 1814.80] -orientation R0
place_macro -macro_name {data_mem_quad0.0.1.u_macro} -location [list 1827.57 1814.80] -orientation R0
place_macro -macro_name {data_mem_quad1.0.0.u_macro} -location [list 2687.77 1814.80] -orientation R0
place_macro -macro_name {data_mem_quad1.0.1.u_macro} -location [list 3547.97 1814.80] -orientation R0
place_macro -macro_name {data_mem_quad2.0.0.u_macro} -location [list 4408.17 1814.80] -orientation R0
place_macro -macro_name {data_mem_quad2.0.1.u_macro} -location [list 107.17 3191.12] -orientation R0
place_macro -macro_name {data_mem_quad3.0.0.u_macro} -location [list 967.37 3191.12] -orientation R0
place_macro -macro_name {data_mem_quad3.0.1.u_macro} -location [list 1827.57 3191.12] -orientation R0
place_macro -macro_name {sram.0.0.u_macro} -location [list 2687.77 3191.12] -orientation R0
place_macro -macro_name {sram_1.0.0.u_macro} -location [list 3547.97 3191.12] -orientation R0
place_macro -macro_name {tag_mem.0.0.u_macro} -location [list 4408.17 3191.12] -orientation R0



place_pins -hor_layers met3 -ver_layers met2

read_sdc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/integration/student-mini/cpu_constraint.sdc

global_placement -density 0.30
detailed_placement
clock_tree_synthesis -buf_list "sky130_fd_sc_hd__buf_2"
set_propagated_clock [all_clocks]
detailed_placement
global_route
estimate_parasitics -global_routing
repair_timing -hold
detailed_placement
global_route
detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_full.rpt -droute_end_iter 30
estimate_parasitics -global_routing
report_checks -path_delay max -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_full_max.rpt
report_checks -path_delay min -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_full_min.rpt
write_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/unit_full.v
report_design_area
puts "FULL_DONE"
exit
