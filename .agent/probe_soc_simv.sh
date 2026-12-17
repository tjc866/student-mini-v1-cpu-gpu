#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
D=sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/gateware
echo "=== sim.v: module/endmodule/include 计数 ==="
grep -c '^module ' "$D/sim.v"; grep -c '^endmodule' "$D/sim.v"; grep -c '`include' "$D/sim.v"
echo "=== sim.v 前 80 行 ==="
sed -n '1,80p' "$D/sim.v" | cut -c1-140
echo "=== 优化后 build 里的子目录/文件 ==="
ls "$D/.." 2>/dev/null | head -10
ls sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/ 2>/dev/null
