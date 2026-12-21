#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== top.v 里 vortex_sp 实例名 ==="
grep -oE "[A-Za-z0-9_.]+ +vortex_sp_32x1024_w4|vortex_sp_32x1024_w4 +[A-Za-z0-9_.]+" gate/netlist/top.v | head -5
grep -oE "vortex_sp_32x1024_w4" gate/netlist/top.v | wc -l
grep -n "vortex_sp_32x1024_w4" gate/netlist/top.v | head -3
echo "=== rom bank 实例名 ==="
grep -oE "student_mini_cpu_rom_bank_[0-9]+ +[A-Za-z0-9_.]+" gate/netlist/top.v | head -5
grep -n "student_mini_cpu_rom_bank_00" gate/netlist/top.v | head -2
echo "=== LEF 尺寸 ==="
zcat physical/cpu/rom-bank-00/abstract/student_mini_cpu_rom_bank_00.lef.gz 2>/dev/null | head -5
zcat physical/cpu/rom-bank-00/abstract/student_mini_cpu_rom_bank_00.lef.gz 2>/dev/null | wc -l
