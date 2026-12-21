#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 找课程作者的整芯片物理脚本 ==="
find . -name "run_student_mini_platform_physical*" -o -name "audit_student_mini_route*" -o -name "audit_platform_route*" 2>/dev/null | head
echo "=== physical/cpu/top/config ==="
ls physical/cpu/top/config
echo "--- macro-placement.tcl 头 ---"
head -30 physical/cpu/top/config/macro-placement.tcl 2>/dev/null
echo "--- config.mk 头 ---"
head -30 physical/cpu/top/config/config.mk 2>/dev/null
echo "=== rom bank abstract 里有什么 ==="
ls physical/cpu/rom-bank-00/abstract 2>/dev/null
