#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
echo "=== ibus_dat_r names in gatesim map ==="
grep -E 'build_soc_coursesimsoc_ibus_dat_r' gate/work/program-soc-orig2/names.txt | head -4 | cut -c1-90
echo "count: $(grep -cE 'build_soc_coursesimsoc_ibus_dat_r' gate/work/program-soc-orig2/names.txt)"
echo "=== ibus_dat_r bits in synth netlist ==="
grep -oE 'build_soc_coursesimsoc_ibus_dat_r(\[[0-9]+\])?' gate/soc/soc_baseline_synth_clean.v | sort -u | head -5
grep -c 'build_soc_coursesimsoc_ibus_dat_r' gate/soc/soc_baseline_synth_clean.v
