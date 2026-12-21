#!/usr/bin/env bash
echo "=== 搜 /mnt/c 常见目录 ==="
for d in /mnt/c/Users/*/Downloads /mnt/c/Users/*/Desktop /mnt/c/Users/*/Documents /mnt/d/Tjc; do
  [ -d "$d" ] || continue
  timeout 60 find "$d" -iname "vortex_sp*" 2>/dev/null | head -5
done
echo "=== 搜 mnt/d 顶层 ==="
timeout 120 find /mnt/d -maxdepth 4 -iname "*vortex_sp*" 2>/dev/null | head -10
echo done
