read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/merged.lef
read_liberty /home/TJC/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/variants/w8a8_lane_en.v
link_design w8a8_lane
set __blk [ord::get_db_block]
foreach nm {one_ zero_} {
  set __n [$__blk findNet $nm]
  if {$__n != "NULL"} { $__n setSigType SIGNAL }
}
foreach __c {sky130_fd_sc_hd__conb_1/HI sky130_fd_sc_hd__conb_1/LO} {
  if {[catch {insert_tiecells $__c} __e]} { puts "tie $__c failed: $__e" }
}
create_clock -name clk -period 10.0 [get_ports clk_i]
set_input_delay 1.0 -clock clk [all_inputs]
set_output_delay 1.0 -clock clk [all_outputs]
# 异步复位不是同步数据路径：按惯例设为 false path（复位去抖/同步属系统层）
set_false_path -from [get_ports rst_ni]
initialize_floorplan -utilization 25 -aspect_ratio 1.0 -core_space 2.0 -site unithd
make_tracks
place_pins -hor_layers met3 -ver_layers met2
global_placement -density 0.45
detailed_placement
repair_design
detailed_placement
clock_tree_synthesis -buf_list "sky130_fd_sc_hd__buf_2"
set_propagated_clock [all_clocks]
detailed_placement
global_route
estimate_parasitics -global_routing
set_wire_rc -signal -layer met1
set_wire_rc -clock -layer met3
repair_timing -setup
repair_timing -hold
detailed_placement
global_route
detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
estimate_parasitics -global_routing
set __ant0 [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
puts "ANTENNA0=$__ant0"
set __ant $__ant0
for {set __k 0} {$__k < 4 && $__ant > 0} {incr __k} {
  repair_antennas sky130_fd_sc_hd__diode_2 -iterations 5 -allow_congestion
  detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
  estimate_parasitics -global_routing
  set __ant [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
  puts "ANTENNA_ROUND=$__k rest=$__ant"
}
estimate_parasitics -placement
repair_timing -hold
detailed_placement
global_route
detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
estimate_parasitics -global_routing
set __antH [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
puts "ANTENNA_AFTER_HOLD=$__antH"
set __ant $__antH
for {set __k 0} {$__k < 3 && $__ant > 0} {incr __k} {
  repair_antennas sky130_fd_sc_hd__diode_2 -iterations 5 -allow_congestion
  detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
  estimate_parasitics -global_routing
  set __ant [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
  puts "ANTENNA_H_ROUND=$__k rest=$__ant"
}
report_checks -path_delay max -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_gpupipe_max.rpt
report_checks -path_delay min -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_gpupipe_min.rpt
write_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/unit_gpupipe.v
report_design_area
puts "GPUPIPE_DONE"
exit
