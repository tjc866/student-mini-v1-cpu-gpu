read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.tech.lef
read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.macro.mod.lef
read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_ram_macros.lef
read_liberty /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
read_liberty /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_ram_macros.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull.v
link_design Vortex
set block [ord::get_db_block]
set n 0
foreach inst [$block getInsts] {
  set mn [[$inst getMaster] getName]
  if {[string match VX_RAM_* $mn]} {
    incr n
    puts "MACRO_INST $mn [$inst getName]"
  }
}
puts "MACRO_COUNT $n"
report_design_area
puts "VORTEX_RAM_LINK_OK"
exit
