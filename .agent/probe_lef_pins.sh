#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
L=gate/models/vortex_sp_32x1024_w4_grid.lef
echo "LEF pins: $(grep -c '^  PIN ' "$L")"
grep '^  PIN ' "$L" | head -6
echo "LEF pin names (tail):"
grep '^  PIN ' "$L" | tail -4
echo "LEF dout1 pins:"
grep '^  PIN dout1' "$L" | head -3
grep '^  PIN dout1' "$L" | wc -l
echo "LEF wmask0:"
grep '^  PIN wmask0' "$L"
echo "LEF addr:"
grep '^  PIN addr0' "$L" | head -2
grep '^  PIN addr0' "$L" | wc -l
echo "--- liberty pins ---"
grep -oE 'pin\([A-Za-z0-9_\[\]]+\)' gate/models/vortex_sp_32x1024_w4_typ.lib | sort | uniq | head -10
grep -c 'pin(' gate/models/vortex_sp_32x1024_w4_typ.lib
