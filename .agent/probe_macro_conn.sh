#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
P=gate/pnr/unit_full.v
echo "=== synth macro instance (banks_0) ==="
grep -n -A6 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0' "$S" | head -8 | cut -c1-200
echo "=== synth dout1 of banks_0: find the dout1 line ==="
ln=$(grep -n 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0' "$S" | head -1 | cut -d: -f1)
sed -n "${ln},$((ln+20))p" "$S" | grep -n 'dout1\|addr0\|csb0\|din0' | head -8 | cut -c1-200
echo "=== pnr banks_0 addr0/dout1 lines ==="
ln2=$(grep -n 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0' "$P" | head -1 | cut -d: -f1)
sed -n "${ln2},$((ln2+30))p" "$P" | grep -n 'dout1\|addr0\|csb0\|din0' | head -8 | cut -c1-200
