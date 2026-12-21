#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== physical/cpu/top 详情 ==="
ls -l physical/cpu/top/ | head -20
echo "=== reaudit-of ==="
ls physical/cpu/top/reaudit-of 2>/dev/null | head
echo "=== 6_final.v.gz 头 ==="
zcat physical/cpu/top/6_final.v.gz 2>/dev/null | head -15
echo "=== 行数 ==="
zcat physical/cpu/top/6_final.v.gz 2>/dev/null | wc -l
echo "=== 里有无 w8a8/ sky130 ==="
zcat physical/cpu/top/6_final.v.gz 2>/dev/null | grep -c sky130_fd_sc_hd
zcat physical/cpu/top/6_final.v.gz 2>/dev/null | grep -c w8a8
