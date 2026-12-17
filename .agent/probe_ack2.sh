#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
echo "=== iBusWishbone / ibus nets in synth netlist ==="
grep -oE 'VexRiscv\.iBusWishbone_[A-Z_]+|build_soc_coursesimsoc_ibus_[a-z_]+' "$S" | sort | uniq -c | head -20
echo "=== was ACK merged? search drivers of iBusWishbone_ACK ==="
grep -n 'iBusWishbone_ACK' "$S" | head -6 | cut -c1-150
echo "=== ibus_ack net ==="
grep -n 'build_soc_coursesimsoc_ibus_ack' "$S" | head -4 | cut -c1-150
