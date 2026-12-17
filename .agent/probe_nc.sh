#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
P=gate/pnr/unit_full.v
echo "NC count: $(grep -c '_NC' "$P")"
grep -n '_NC1\b' "$P" | head -5
echo "--- banks_0 instance full ---"
ln=$(grep -n 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0' "$P" | head -1 | cut -d: -f1)
sed -n "${ln},$((ln+28))p" "$P" | cut -c1-150
