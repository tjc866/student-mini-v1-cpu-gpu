#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== DEF 里 sram.0.0.storage 的放置 ==="
zcat physical/cpu/top/6_final.def.gz | grep -m3 "sram.0.0.storage"
echo "=== DEF 里 mini_rom.bank_00 ==="
zcat physical/cpu/top/6_final.def.gz | grep -m2 "mini_rom.bank_00"
echo "=== DEF 里 DIEAREA ==="
zcat physical/cpu/top/6_final.def.gz | grep -m2 "DIEAREA"
echo "=== DEF 里 ROW 数量 ==="
zcat physical/cpu/top/6_final.def.gz | grep -c "^ROW "
