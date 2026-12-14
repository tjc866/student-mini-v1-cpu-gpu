#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
RTL=$ROOT/sources/shared/rtl
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
LOG=$ROOT/gate/logs/gate-fast-synth.txt
cat > /tmp/fast.ys <<EOT
read_verilog -sv $RTL/w8a8_mmio.sv
read_verilog -sv $RTL/q22_requantize_int8.sv
read_verilog -sv $RTL/int32_scale_to_q5_11.sv
read_verilog -sv $RTL/fp32_scale_check.sv
hierarchy -top w8a8_mmio
synth -top w8a8_mmio -flatten -noabc
dfflibmap -liberty $LIB
abc -liberty $LIB -fast
opt_clean
stat
write_verilog -noattr $ROOT/gate/unit/w8a8_mmio_fast.v
EOT
echo "=== abc -fast 开始 $(date '+%F %T') ===" >> "$LOG"
cd "$ROOT/gate/unit" || exit 1
timeout -k 30 2400 yosys /tmp/fast.ys > "$ROOT/gate/logs/gate-fast-raw.log" 2>&1
echo "rc=$? $(date '+%F %T')" >> "$LOG"
grep -E "Number of cells|Chip area" "$ROOT/gate/logs/gate-fast-raw.log" | tail -3 >> "$LOG"
if [ -f "$ROOT/gate/unit/w8a8_mmio_fast.v" ]; then
    echo "✅ 网表 $(ls -lh "$ROOT/gate/unit/w8a8_mmio_fast.v" | awk '{print $5}')" >> "$LOG"
    echo "\$lut 残留: $(grep -c '\$lut' "$ROOT/gate/unit/w8a8_mmio_fast.v")" >> "$LOG"
    echo "sky130 单元: $(grep -c 'sky130_fd_sc_hd__' "$ROOT/gate/unit/w8a8_mmio_fast.v")" >> "$LOG"
else
    echo "未生成" >> "$LOG"
fi
