#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
P=gate/pnr/unit_full.v
echo "=== macro instance in pnr netlist (first) ==="
grep -n -A22 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0' "$P" | head -24 | cut -c1-160
echo "=== count dout1 occurrences ==="
grep -c 'dout1' "$P"
echo "=== _000610_ in pnr (all) ==="
grep -n '\b_000610_\b' "$P" | cut -c1-140
echo "=== is _068943_ in pnr? ==="
grep -c '_068943_' "$P"
