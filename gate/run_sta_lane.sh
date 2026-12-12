#!/usr/bin/env bash
# GPU 单元的块级综合 + STA（与 CPU 单元对称，补"副作用"证据）。
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
ORFS=sources/third_party/src/openroad-flow-scripts
STA=$ORFS/tools/OpenROAD/build/src/sta/sta
LIB=$(ls "$HOME"/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
mkdir -p gate/logs gate/variants

[ -x "$STA" ] || { echo "找不到 OpenSTA"; exit 1; }

echo "=== 1) 把 GPU 单元转成 Verilog ==="
yosys -q -p "read_verilog -sv gpu/rtl/w8a8_lane.sv \
  sources/shared/rtl/int32_scale_to_q5_11.sv sources/shared/rtl/fp32_scale_check.sv \
  sources/shared/rtl/q22_requantize_int8.sv; \
  hierarchy -top w8a8_lane; proc; write_verilog -noattr gate/variants/w8a8_lane.v" 2>&1 | tail -3
ls -l gate/variants/w8a8_lane.v || exit 1

echo "=== 2) 映射到 sky130 ==="
timeout -k 10 900 yosys -p "
  read_verilog gate/variants/w8a8_lane.v
  hierarchy -check -top w8a8_lane
  synth -top w8a8_lane -noabc
  dfflibmap -liberty $LIB
  abc -liberty $LIB -fast
  clean
  stat -liberty $LIB
  write_verilog -noattr gate/variants/w8a8_lane_mapped.v
" > gate/logs/yosys-lane.log 2>&1
echo "rc=$?"
grep -E "Chip area|Number of cells" gate/logs/yosys-lane.log | tail -3

echo "=== 3) STA ==="
cat > gate/sta_lane.tcl <<EOF
read_liberty $LIB
read_verilog $PWD/gate/variants/w8a8_lane_mapped.v
link_design w8a8_lane
create_clock -name core_clock -period 10.0 [get_ports clk_i]
set non_clock_inputs [delete_from_list [all_inputs] [get_ports clk_i]]
set_input_delay 1.0 -clock core_clock \$non_clock_inputs
set_output_delay 1.0 -clock core_clock [all_outputs]
report_wns
report_tns
EOF
"$STA" -no_init -exit gate/sta_lane.tcl > gate/logs/sta-lane.log 2>&1
echo "rc=$?"
grep -E "^wns|^tns" gate/logs/sta-lane.log
