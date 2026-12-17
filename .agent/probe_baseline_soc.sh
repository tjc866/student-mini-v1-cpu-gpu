#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 不含 w8a8 的 SoC build（候选基线）==="
for f in sources/build/student-mini/cpu/*/soc/gateware/sim.v; do
  c=$(grep -c 'w8a8' "$f" 2>/dev/null)
  if [ "$c" = "0" ]; then
    sz=$(stat -c %s "$f" 2>/dev/null)
    echo "$sz  $f"
  fi
done | sort -rn | head -8
echo "=== 优化后 build 的文件 ==="
ls sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/ 2>/dev/null | head
echo "=== 优化后 sim.v 里的宏/子模块 ==="
D=sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/gateware
grep -oE '\b(vortex_sp_[a-z0-9_]+|[a-z_]*rom_bank[a-z0-9_]*|spram|pseudoram[a-z_]*)\b' "$D/sim.v" 2>/dev/null | sort | uniq -c | head -10
tail -3 "$D/sim.v" 2>/dev/null | cut -c1-80
