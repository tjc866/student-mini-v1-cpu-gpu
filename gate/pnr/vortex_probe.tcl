read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.tech.lef
read_lef /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lef/NangateOpenCellLibrary.macro.mod.lef
read_liberty /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
read_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/syn/yosys/build_Vortex/out/Vortex_mapped.v
link_design Vortex
report_design_area
puts "VORTEX_LINK_OK"
exit
