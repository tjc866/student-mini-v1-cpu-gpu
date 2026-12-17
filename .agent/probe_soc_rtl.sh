#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
D=sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/gateware
echo "=== gateware dir ==="; ls "$D" | head -12
echo "=== sim.v module/子模块引用 ==="
grep -n '^module ' "$D/sim.v" | head -8
grep -c 'w8a8_mmio' "$D/sim.v"
grep -n 'VexRiscv' "$D/sim.v" | head -3
echo "=== build_sim.sh ==="
cat "$D/build_sim.sh" 2>/dev/null | head -40
