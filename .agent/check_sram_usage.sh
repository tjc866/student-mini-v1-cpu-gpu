#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/sim_baseline_cut.v
echo "--- sram declaration / usage in sim_baseline_cut.v"
grep -n '\bsram\b' "$S" | head -20
