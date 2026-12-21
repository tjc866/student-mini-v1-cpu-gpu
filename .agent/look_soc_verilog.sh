#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== SoC gateware 目录 ==="
ls sources/build/student-mini/cpu/*/soc/gateware/ 2>/dev/null | head -20
echo "=== 找生成的 soc verilog ==="
find sources/build/student-mini -maxdepth 5 -name "*.v" 2>/dev/null | head -20
find sources/build/student-mini -maxdepth 5 -name "sim.v" 2>/dev/null | head -5
echo "=== 找 57k 级别的 netlist / mapped ==="
find . -name "mapped.v" 2>/dev/null | head -5
ls -l gate/netlist/top.v
