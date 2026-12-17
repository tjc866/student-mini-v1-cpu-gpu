#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
echo "=== DAT_MISO_regNext in netlist ==="
grep -n 'DAT_MISO_regNext' "$S" | head -6 | cut -c1-160
echo "=== flop with Q = regNext[0] ==="
grep -n -B3 'Q(\\VexRiscv.iBusWishbone_DAT_MISO_regNext \[0\])' "$S" | head -12 | cut -c1-160
echo "=== any regNext name variants ==="
grep -oE 'VexRiscv\.iBusWishbone_DAT_MISO[A-Za-z_0-9]*' "$S" | sort -u | head -8
