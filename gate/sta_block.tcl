read_liberty /home/TJC/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/designs/src/w8a8_mmio/w8a8_mmio_mapped.v
link_design w8a8_mmio
create_clock -name core_clock -period 10.0 [get_ports clk_i]
set non_clock_inputs [delete_from_list [all_inputs] [get_ports clk_i]]
set_input_delay 1.0 -clock core_clock $non_clock_inputs
set_output_delay 1.0 -clock core_clock [all_outputs]
puts "===== WNS/TNS ====="
report_wns
report_tns
puts "===== 最差 3 条路径（按 slack 排序）====="
report_checks -path_delay max -sort_by_slack -group_count 3 -digits 3
puts "===== 违例端点统计 ====="
report_check_types -violators
puts "===== 面积 ====="
report_design_area
