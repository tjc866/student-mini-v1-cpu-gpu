#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
latest=$(ls -dt sources/build/student-mini/cpu/*/soc/gateware 2>/dev/null | head -1)
echo "latest gateware: $latest"
ls -l "$latest/sim.v" 2>/dev/null
echo "=== sim.v 头 ==="
head -30 "$latest/sim.v"
echo "=== sim.v 里模块数 ==="
grep -c "^module " "$latest/sim.v"
echo "=== 有没有 w8a8 ==="
grep -c "w8a8" "$latest/sim.v"
