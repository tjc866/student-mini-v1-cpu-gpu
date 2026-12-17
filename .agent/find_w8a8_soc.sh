#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
for f in sources/build/student-mini/cpu/*/soc/gateware/sim.v; do
  c=$(grep -c 'w8a8' "$f" 2>/dev/null)
  [ "$c" != "0" ] && echo "$c  $f"
done | sort -rn | head -8
echo "--- modules dir of first-case-ok:"
ls sources/build/student-mini/cpu/first-case-ok/soc/gateware/modules/ 2>/dev/null | head
echo "--- is w8a8_mmio a module in the sim.v or a submodule?"
grep -n 'w8a8_mmio w8a8_mmio' sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v | head -3
echo "--- inside sim.v: functions/modules referencing w8a8:"
grep -n 'w8a8\|mmio' sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v | head -5
