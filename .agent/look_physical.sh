#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== physical/cpu 结构 ==="
find physical/cpu -maxdepth 3 -type d 2>/dev/null | head -20
echo "=== physical/cpu 里找 lib/lef ==="
find physical/cpu -iname "*.lib" -o -iname "*.lef" 2>/dev/null | head -20
echo "=== physical/cpu/top 内容 ==="
ls physical/cpu/top 2>/dev/null | head -20
echo "=== 找 sram 相关目录 ==="
find physical -maxdepth 3 -type d -iname "*sram*" -o -maxdepth 3 -type d -iname "*sp*" 2>/dev/null | head
