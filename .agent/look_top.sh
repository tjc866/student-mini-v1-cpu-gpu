#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== gate/netlist/top.v 头 ==="
head -20 gate/netlist/top.v
echo "=== 大小/行数 ==="
wc -l gate/netlist/top.v
echo "=== top.v 里的模块/宏实例统计 ==="
grep -oE "^ *(module|sky130_sram\w*|vortex_sp\w*|rom\w*)" gate/netlist/top.v | sort | uniq -c | head
echo "=== 找 rom-bank 和 sram 实例 ==="
grep -oE "rom_bank\w*|vortex_sp_32x1024_w4\w*|sky130_sram\w*" gate/netlist/top.v | sort | uniq -c | head
