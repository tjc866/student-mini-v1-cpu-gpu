#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 找 vortex_sp 的所有文件 ==="
find . -iname "*vortex_sp*" -not -path "./gate/models/*" 2>/dev/null | head -20
echo "=== 找 physical 目录 ==="
ls sources/physical 2>/dev/null | head; ls physical 2>/dev/null | head
find . -maxdepth 3 -type d -iname "*physical*" 2>/dev/null | head
echo "=== 找 SRAM 的 lib（其它名字）==="
find . -iname "*.lib" -not -path "./gate/*" 2>/dev/null | head -20
