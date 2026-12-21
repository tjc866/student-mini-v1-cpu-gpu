#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
for d in sources/build/student-mini/cpu/*/soc/gateware; do
  h=$(basename $(dirname $(dirname $d)))
  v=""
  if [ -x "$d/obj_dir/Vsim" ]; then v="Vsim"; fi
  n=$(grep -c 'w8a8_mmio' "$d/sim.v" 2>/dev/null || echo 0)
  echo "$h  Vsim=$v  w8a8_hits=$n"
done
echo "--- first-case-ok ---"
n=$(grep -c 'w8a8_mmio' sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v 2>/dev/null || echo 0)
echo "w8a8_hits=$n"
ls sources/build/student-mini/cpu/first-case-ok/soc/gateware/obj_dir
