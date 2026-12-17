#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
echo "=== net _002129_ driver / users ==="
grep -n '_002129_' "$S" | head -8 | cut -c1-150
echo "=== gatesim names for _002129_ ==="
grep -n ' _002129_$' gate/work/program-soc-orig2/names.txt | head -3
