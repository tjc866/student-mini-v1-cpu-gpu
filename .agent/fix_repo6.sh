#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 取回被删的 power 文件 ==="
git checkout -- power/cpu/p2-seed01/bank18/power.rpt.gz 2>&1 | tail -2
echo "=== 检查 RTL 是否含修复 ==="
grep -n "d = '0;" sources/shared/rtl/q22_requantize_int8.sv | head -2
grep -n "for (int i" sources/shared/rtl/q22_requantize_int8.sv | head -2
echo "=== 提交工作区改动 ==="
git add cpu/REPORT.md sources/shared/rtl/q22_requantize_int8.sv sources/shared/rtl/q22_requantize_int8_new.sv 2>/dev/null
git add -f gate/pnr/timing_final_max.rpt gate/pnr/timing_final_min.rpt gate/pnr/drc_final.rpt \
    gate/logs/pnr-timingfix4-raw.log gate/pnr/final_route.tcl 2>/dev/null
git commit -q -m "时序优化: 7级除法 RTL 修复(d='0, for int i) + P&R 结果(单元17965 面积95.7k WNS-50ns DRC0)" 2>&1 | tail -2
git log --oneline -2
echo "=== 状态 ==="
git status --short | head -6
