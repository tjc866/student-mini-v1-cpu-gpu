#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
GW=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/obj_dir
echo "=== sim top ibus signals in RTL model ==="
for n in ibus_adr ibus_cyc ibus_stb ibus_ack ibus_we ibus_dat_r ibus_dat_w; do
  printf '%-10s %s\n' "$n" "$(grep -c "__PVT__build_soc_coursesimsoc_$n" "$GW/Vsim_sim.h")"
done
echo "=== VexRiscv iBusWishbone signals ==="
grep -c 'iBusWishbone' "$GW/Vsim_VexRiscv.h"
grep -oE '__PVT__iBusWishbone_[A-Z_]+' "$GW/Vsim_VexRiscv.h" | sort -u | head -12
echo "=== gatesim names for ibus ==="
grep -E 'ibus_(adr|cyc|stb|ack|we|dat_r)\[' /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/work/program-soc-orig2/names.txt | head -6
