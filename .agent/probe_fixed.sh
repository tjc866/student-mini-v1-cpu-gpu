#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
P=gate/pnr/unit_full_fixed.v
ln=$(grep -n 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0' "$P" | head -1 | cut -d: -f1)
sed -n "${ln},$((ln+16))p" "$P" | cut -c1-200
echo "=== model ports ==="
grep -n 'addr0\|addr1\|din0\|wmask0\|dout1' gate/models/vortex_sp_32x1024_w4.v | head -10
