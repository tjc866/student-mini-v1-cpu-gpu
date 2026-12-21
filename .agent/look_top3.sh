#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== top.v 里有没有 w8a8 相关 ==="
grep -ci "w8a8" gate/netlist/top.v
grep -oE "w8a8\w*|u_rq\w*|u_q511\w*" gate/netlist/top.v | sort | uniq -c | head
echo "=== top.v 里的子模块（非 sky130 非 wire）==="
grep -oE "^ *(module|[A-Za-z_][A-Za-z0-9_]*) " gate/netlist/top.v | awk '{print $1}' | sort -u | grep -v sky130 | head -20
echo "=== rom_bank/ vortex_sp 的模块定义在哪 ==="
head -3 gate/netlist/rom-bank-00.v
head -5 gate/models/vortex_sp_32x1024_w4.v
echo "=== 文件时间 ==="
ls -l gate/netlist/top.v gate/models/
