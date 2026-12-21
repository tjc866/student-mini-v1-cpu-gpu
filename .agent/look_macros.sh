#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== gate/models ==="; ls gate/models 2>/dev/null | head
echo "=== gate/netlist ==="; ls gate/netlist 2>/dev/null | head -20
echo "=== 整芯片 netlist 里的宏实例 ==="
for f in gate/netlist/*.v gate/netlist-ours/*.v; do
  [ -f "$f" ] && { echo "--- $f"; grep -oE "\\\\?[A-Za-z_0-9]*sram[A-Za-z_0-9]*" "$f" | sort -u | head -8; }
done 2>/dev/null | head -40
echo "=== gen_sram_lib.py 头部 ==="
head -20 gate/gen_sram_lib.py
