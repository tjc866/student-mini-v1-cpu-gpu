#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 谁引用 gate/netlist/top.v ==="
grep -rln "netlist/top.v\|netlist/top\b" --include=*.sh --include=*.py --include=*.tcl --include=*.md . 2>/dev/null | head -10
echo "=== 找与整芯片物理相关的脚本 ==="
ls gate/*.sh
echo "=== gate/logs 里 top 相关 ==="
grep -rln "top" gate/logs/*.txt 2>/dev/null | head -5
echo "=== 看 gate/build_ho.sh / build_j2.sh / chain.sh ==="
head -20 gate/build_ho.sh
