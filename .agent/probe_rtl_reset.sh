#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/sim_baseline_cut.v
echo "=== reset_storage / por in RTL ==="
grep -n 'reset_storage\|por\b\|\.reset\b' "$S" | head -14 | cut -c1-140
echo "=== VexRiscv reset connection ==="
grep -n -B2 -A2 'VexRiscv.*reset\|\.reset (' "$S" | head -20 | cut -c1-140
