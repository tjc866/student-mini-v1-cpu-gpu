read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.tech.lef
read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.macro.mod.lef
read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_ram_macros.lef
read_liberty /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
read_liberty /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_ram_macros.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull.v
link_design Vortex
initialize_floorplan -die_area {0 0 1600 1600} -core_area {0 0 1600 1600} -site FreePDK45_38x28_10R_NP_162NW_34O
make_tracks
set block [ord::get_db_block]
set i 0
foreach inst [$block getInsts] {
  set mn [[$inst getMaster] getName]
  if {[string match VX_RAM_* $mn]} {
    set nm [$inst getName]
    set col [expr {$i % 6}]
    set row [expr {$i / 6}]
    set x [expr {100.0 + $col * 250.0}]
    set y [expr {60.0 + $row * 225.0}]
    place_macro -macro_name $nm -location [list $x $y] -orientation R0
    incr i
  }
}
puts "RAMFULL_MACROS_PLACED $i"
place_pins -hor_layers metal3 -ver_layers metal2
global_placement -density 0.55
puts "RAMFULL_GP_DONE"
detailed_placement
puts "RAMFULL_DP_DONE"
global_route -congestion_iterations 5 -allow_congestion -verbose
puts "RAMFULL_GR1_DONE"
estimate_parasitics -global_routing
global_route -congestion_iterations 5 -allow_congestion -verbose
puts "RAMFULL_GR2_DONE"
write_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.v
write_def /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed.def
puts "RAMFULL_ALL_DONE"
exit
