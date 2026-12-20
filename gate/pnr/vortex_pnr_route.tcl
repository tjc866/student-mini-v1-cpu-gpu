read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.tech.lef
read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.macro.mod.lef
read_liberty /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_noram.v
link_design Vortex
initialize_floorplan -die_area {0 0 1500 1500} -core_area {0 0 1500 1500} -site FreePDK45_38x28_10R_NP_162NW_34O
make_tracks
place_pins -hor_layers metal3 -ver_layers metal2
global_placement -density 0.55
detailed_placement
puts "PROBE2_PLACED"
global_route -congestion_iterations 5 -allow_congestion -verbose
puts "PROBE2_GR1_DONE"
estimate_parasitics -global_routing
global_route -congestion_iterations 5 -allow_congestion -verbose
puts "PROBE2_GR2_DONE"
write_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_probe_routed.v
write_def /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_probe_routed.def
puts "PROBE2_ALL_DONE"
exit
