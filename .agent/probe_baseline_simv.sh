#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 基线 build_sim.sh 的 --cc 源 ==="
cat sources/build/student-mini/cpu/first-case-ok/soc/gateware/build_sim.sh 2>/dev/null | tr ' ' '\n' | grep -E '\.(v|sv)$' | sed 's|.*/student-mini-v1-cpu-gpu/||' | head -20
echo "=== 基线 sim.v 是否含 VexRiscv 实例 ==="
grep -c 'VexRiscv' sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v
echo "=== 优化后与基线 sim.v 大小/差异 ==="
ls -l sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/gateware/sim.v | awk '{print $5, $9}'
diff -q sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/gateware/sim.v && echo SAME || echo DIFF
