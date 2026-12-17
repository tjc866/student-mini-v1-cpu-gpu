#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
P=gate/pnr/unit_full_fixed.v
S=gate/soc/soc_baseline_synth_clean.v
echo "=== fixed banks_0 din0 / addr0 / wmask0 / dout1 lines ==="
ln=$(grep -n 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0.0.0.u_macro' "$P" | head -1 | cut -d: -f1)
sed -n "${ln},$((ln+12))p" "$P" | cut -c1-220
echo "=== synth banks_0 din0 line ==="
ln2=$(grep -n 'vortex_sp_32x1024_w4 .VexRiscv.IBusCachedPlugin_cache.banks_0.0.0.u_macro' "$S" | head -1 | cut -d: -f1)
sed -n "${ln2},$((ln2+12))p" "$S" | cut -c1-220
echo "=== model shape ==="
python3 - <<'EOF'
import re
t = open('gate/models/vortex_sp_32x1024_w4.v').read()
for l in t.splitlines():
    if re.search(r'(input|output).*wire', l): print(l.strip())
EOF
