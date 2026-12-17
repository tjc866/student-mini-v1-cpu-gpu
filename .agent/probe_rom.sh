#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/sim_baseline_cut.v
echo "=== rom memory block ==="
grep -n 'Memory rom' -A12 "$S" | head -16 | cut -c1-140
echo "=== rom related wires ==="
grep -oE 'build_soc_coursesimsoc_rom[a-z_]*' "$S" | sort -u | head -10
echo "=== ibus -> rom path ==="
grep -n 'rom_adr0\|rom_dat_r' "$S" | head -8 | cut -c1-140
