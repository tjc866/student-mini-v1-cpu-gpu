#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
echo "=== flop cells with Q = dBusWishbone_DAT_MISO_regNext ==="
grep -n -B2 -A2 'Q(\\VexRiscv.dBusWishbone_DAT_MISO_regNext' "$S" | head -16 | cut -c1-160
echo "=== try other quoting: lines containing regNext and D( or Q( ==="
grep -n 'regNext' "$S" | grep -E '\.D\(|\.Q\(' | head -6 | cut -c1-160
echo "=== search flop D connected to a net that is checked ==="
grep -n -B1 'Q(\\VexRiscv.dBusWishbone_DAT_MISO_regNext' "$S" | head -8 | cut -c1-160
