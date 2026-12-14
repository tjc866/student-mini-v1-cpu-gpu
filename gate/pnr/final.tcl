read_lef /home/TJC/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095/sky130A/libs.ref/sky130_fd_sc_hd/techlef/sky130_fd_sc_hd.tlef
read_lef /home/TJC/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095/sky130A/libs.ref/sky130_fd_sc_hd/lef/sky130_fd_sc_hd.lef
read_liberty /home/TJC/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/unit/w8a8_mmio_fast.v
link_design w8a8_mmio
create_clock -name clk -period 10.0 [get_ports clk_i]
set_input_delay 1.0 -clock clk [remove_from_collection [all_inputs] [get_ports clk_i]]
set_output_delay 1.0 -clock clk [all_outputs]
initialize_floorplan -utilization 35 -aspect_ratio 1.0 -core_space 2.0
make_tracks
place_pins -hor_layers met3 -ver_layers met2
global_placement -density 0.6
detailed_placement
clock_tree_synthesis -buf_list "sky130_fd_sc_hd__buf_2"
set_propagated_clock [all_clocks]
write_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/unit_placed.v
report_checks -path_delay max -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_max.rpt
report_checks -path_delay min -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_min.rpt
report_design_area
report_power -corner tt_025C_1v80 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/power.rpt
puts "PNR_DONE"
exit
