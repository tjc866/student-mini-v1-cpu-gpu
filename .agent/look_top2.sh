#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== top.v 里 sky130 单元计数 ==="
grep -c "sky130_fd_sc_hd__" gate/netlist/top.v
echo "=== 非 sky130 的模块实例 ==="
grep -oE "^ *[A-Za-z_][A-Za-z0-9_]* " gate/netlist/top.v | awk '{print $1}' | sort | uniq -c | sort -rn | head -8
echo "=== 是否还有 RTL 风格（assign/*.sv）==="
grep -cE "^\s*assign |always_ff|always @|\$[a-z]" gate/netlist/top.v | head -3
echo "=== 文件时间 ==="
ls -l gate/netlist/top.v gate/pnr/final_route.tcl 2>/dev/null
echo "=== 有没有针对 top 的 P&R 脚本 ==="
ls gate/pnr/*.tcl
