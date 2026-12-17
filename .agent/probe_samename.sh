#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== names for fetchPc_pc / iBusWishbone_ADR ==="
grep -E 'fetchPc_pc\b|fetchPc_pc\[|iBusWishbone_ADR' gate/work/program-soc-orig2/names.txt | head -20 | cut -c1-100
echo "=== netlist wire decl for fetchPc_pc / iBusWishbone_ADR ==="
grep -n -E 'wire .*fetchPc_pc[; ]|wire .*iBusWishbone_ADR' gate/soc/soc_baseline_synth_clean.v | head -6 | cut -c1-120
