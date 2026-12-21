#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== audit_student_mini_route.py 头 ==="
head -60 sources/scripts/audit_student_mini_route.py 2>/dev/null
echo "=== 关键字 ==="
grep -nE "def |simulate|gatesim|netlist|verilog|compare|trace" sources/scripts/audit_student_mini_route.py 2>/dev/null | head -20
echo "=== audit_platform_route.tcl 头 ==="
head -40 sources/integration/student-mini/audit_platform_route.tcl 2>/dev/null
