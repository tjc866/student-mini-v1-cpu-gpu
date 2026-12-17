#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
echo "=== shared_dat_r in netlist ==="
grep -n 'shared_dat_r' "$S" | head -6 | cut -c1-140
echo "=== RTL always block around builder_shared_dat_r ==="
sed -n '2095,2112p' gate/soc/sim_baseline_cut.v | cut -c1-160
