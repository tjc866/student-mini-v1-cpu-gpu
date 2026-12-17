#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v
echo "--- dfi_p0_rddata / rddata_valid:"
grep -n 'dfi_p0_rddata\|dfi_p0_rddata_valid' "$S" | head -8
echo "--- new_banks_read:"
grep -n 'new_banks_read' "$S" | head -6
