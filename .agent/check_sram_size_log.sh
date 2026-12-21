#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 日志里 vortex_sp / sram 尺寸信息 ==="
grep -rhiE "vortex_sp|sram" physical/cpu/top/logs/*.log 2>/dev/null | grep -iE "size|width|height|754|1080|1010|1501" | head -10
echo "=== 日志文件 ==="
ls physical/cpu/top/logs | head
echo "=== DEF 里 sram 的 OBS/边界（如果 DEF 有）==="
zcat physical/cpu/top/6_final.def.gz | grep -n "sram.0.0.storage" | head -5
