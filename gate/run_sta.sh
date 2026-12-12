#!/usr/bin/env bash
# 块级综合 + STA 一键复现：yosys 映射到 sky130 单元，再用 OpenSTA 做时序。
#
# 前置：sky130 PDK（volare）、yosys 0.52、OpenSTA（OpenROAD 构建产物 build/src/sta/sta）
# 用法：bash gate/run_sta.sh
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

ORFS=sources/third_party/src/openroad-flow-scripts
STA=$ORFS/tools/OpenROAD/build/src/sta/sta
LIB=$(ls "$HOME"/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib 2>/dev/null | head -1)
V=$ORFS/flow/designs/src/w8a8_mmio/w8a8_mmio.v
OUT=$ORFS/flow/designs/src/w8a8_mmio/w8a8_mmio_mapped.v
mkdir -p gate/logs

[ -n "$LIB" ] || { echo "找不到 sky130 liberty，先 volare enable --pdk sky130"; exit 1; }
[ -x "$STA" ] || { echo "找不到 OpenSTA：$STA"; exit 1; }

echo "=== 1/2 yosys 映射到 sky130 单元 ==="
yosys -p "
  read_verilog $V
  hierarchy -check -top w8a8_mmio
  synth -top w8a8_mmio -noabc
  dfflibmap -liberty $LIB
  abc -liberty $LIB -fast
  clean
  stat -liberty $LIB
  write_verilog -noattr $OUT
" > gate/logs/yosys-map.log 2>&1
echo "rc=$?"
grep -E "Chip area|Number of cells" gate/logs/yosys-map.log | tail -4

echo "=== 2/2 OpenSTA 时序 ==="
"$STA" -no_init -exit gate/sta_block.tcl > gate/logs/sta-block.log 2>&1
echo "rc=$?"
grep -E "^wns|^tns" gate/logs/sta-block.log
echo "完整报告见 gate/logs/sta-block.log"
