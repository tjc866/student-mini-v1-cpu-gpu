#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
GW=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/obj_dir
echo "=== rom signals in RTL model ==="
for n in coursesimsoc_adr coursesimsoc_dat_r coursesimsoc_ack ibus_ack; do
  printf '%-24s %s\n' "$n" "$(grep -c "__PVT__build_soc_coursesimsoc_$n" "$GW/Vsim_sim.h")"
done
echo "=== gatesim names for rom/coursesimsoc ==="
grep -E 'coursesimsoc_(adr|dat_r|ack)' gate/work/program-soc-orig2/names.txt | head -12 | cut -c1-90
echo "=== ibus_ack in gatesim names ==="
grep -E 'ibus_ack|ibus_dat_r' gate/work/program-soc-orig2/names.txt | head -8 | cut -c1-90
