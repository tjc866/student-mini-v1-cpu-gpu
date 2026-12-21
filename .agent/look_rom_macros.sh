#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== rom-bank-00/abstract ==="
ls physical/cpu/rom-bank-00/abstract | head
echo "=== rom-bank-00/config ==="
ls physical/cpu/rom-bank-00/config | head
echo "=== 找 sdc ==="
ls sources/integration/student-mini/ 2>/dev/null | head
find . -name "cpu_constraint.sdc" 2>/dev/null | head -3
echo "=== 找 rom bank 的 lef/lib（全盘）==="
find . -name "*rom_bank*lef" -o -name "*rom_bank*lib" 2>/dev/null | head -5
find physical/cpu/rom-bank-00 -type f 2>/dev/null | head -10
