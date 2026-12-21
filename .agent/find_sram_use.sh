#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 仓库里提到 sram 宏的地方 ==="
grep -rn --include=*.py --include=*.md --include=*.json -l "sram" sources/integration/litex 2>/dev/null | head -5
echo "=== soc.py 里的 sram 相关 ==="
grep -n "sram\|SRAM\|ram_\|RAM" sources/integration/litex/soc.py | head -20
echo "=== 找整芯片 netlist 里例化的宏名字 ==="
ls -la gate/ | head -20
grep -rl "sky130_sram\|sram_1rw1r" gate 2>/dev/null | head -5
