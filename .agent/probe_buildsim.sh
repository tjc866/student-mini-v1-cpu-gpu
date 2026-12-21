#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
GW=sources/build/student-mini/cpu/first-case-ok/soc/gateware
echo "=== build_sim.sh ==="
cat "$GW/build_sim.sh"
echo "=== obj_dir files ==="
ls -la "$GW/obj_dir" | head -20
echo "=== is there a Vsim.mk anywhere? ==="
find "$GW" -name 'Vsim.mk' -o -name 'Makefile' | head
