read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/merged.lef
read_liberty /home/TJC/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/unit/w8a8_mmio_pipe5.v
link_design w8a8_mmio
create_clock -name clk -period 10.0 [get_ports clk_i]
set_input_delay 1.0 -clock clk [all_inputs]
set_output_delay 1.0 -clock clk [all_outputs]
initialize_floorplan -utilization 25 -aspect_ratio 1.0 -core_space 2.0 -site unithd
make_tracks
place_pins -hor_layers met3 -ver_layers met2
global_placement -density 0.45
detailed_placement
clock_tree_synthesis -buf_list "sky130_fd_sc_hd__buf_2"
set_propagated_clock [all_clocks]
detailed_placement
estimate_parasitics -placement
repair_timing -hold
detailed_placement
set_propagated_clock [all_clocks]
global_route
detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_pipe5h.rpt -droute_end_iter 30
estimate_parasitics -global_routing
report_checks -path_delay max -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_pipe5h_max.rpt
report_checks -path_delay min -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_pipe5h_min.rpt
write_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/unit_pipe5h.v
report_design_area
puts "PIPE5H_DONE"
exit
