#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== gate/netlist 全部文件 ==="
ls gate/netlist | tail -20
echo "=== gate/netlist-ours ==="
ls gate/netlist-ours 2>/dev/null | head -20
echo "=== grep sram in gate/netlist (files) ==="
grep -rl sram gate/netlist 2>/dev/null | head -10
echo "=== 看 gate/logs/pnr-lef.txt 里 sram 宏名 ==="
grep -i "sram" gate/logs/pnr-lef.txt 2>/dev/null | head -10
echo "=== 看 REPORT 里关于 SRAM 宏的说明 ==="
grep -n "SRAM" cpu/REPORT.md | head -10
