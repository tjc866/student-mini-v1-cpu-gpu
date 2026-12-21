#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== gateware dirs ==="
ls sources/build/student-mini/cpu/
echo "=== Vsim artifacts ==="
find sources/build/student-mini/cpu -maxdepth 6 \( -name 'Vsim' -o -name 'Vsim.h' -o -name 'Vsim.mk' \) 2>/dev/null | head -20
echo "=== obj_dir contents (first-case-ok) ==="
ls sources/build/student-mini/cpu/first-case-ok/soc/gateware/obj_dir | head
echo "=== obj_dir (dc2ccf) ==="
ls sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe/soc/gateware/obj_dir 2>/dev/null | head -10
