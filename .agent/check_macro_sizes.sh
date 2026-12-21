#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== ROM bank 00 的 SIZE ==="
grep -E "SIZE|MACRO " gate/fullchip/rom-bank-00.lef | head -5
echo "=== SRAM LEF SIZE ==="
grep -E "SIZE|MACRO " gate/models/vortex_sp_32x1024_w4.lef | head -5
echo "=== package 的 sram.0.0.storage 位置（从 macro-placement.tcl）==="
grep -E "sram.0.0|sram.0.1" physical/cpu/top/config/macro-placement.tcl
echo "=== rom bank 数量与坐标 ==="
grep "mini_rom.bank_0" physical/cpu/top/config/macro-placement.tcl | head -4
