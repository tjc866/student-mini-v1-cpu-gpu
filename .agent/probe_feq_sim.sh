#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
B=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
echo "=== dfi rddata / valid in feq sim.v ==="
grep -n 'dfi_p0_rddata\b\|dfi_p0_rddata_valid\|new_banks_read' "$B/sim.v" | head -8
echo "=== sim_init.cpp ==="
cat "$B/sim_init.cpp"
echo "=== Vsim.h top ports ==="
grep -n 'port\|VL_IN\|VL_OUT' "$B/obj_dir/Vsim.h" | head -20
