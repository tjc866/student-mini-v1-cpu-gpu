#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
echo "=== SDC 头 ==="
head -20 sources/integration/student-mini/cpu_constraint.sdc
echo "=== SDC 大小 ==="
wc -l sources/integration/student-mini/cpu_constraint.sdc
mkdir -p gate/fullchip
echo "=== 解压 ROM 宏 LEF/LIB ==="
for d in physical/cpu/rom-bank-*; do
  n=$(basename "$d")
  [ -f "$d/abstract"/*.lef.gz ] && zcat "$d/abstract"/*.lef.gz > "gate/fullchip/${n}.lef"
  [ -f "$d/abstract"/*.lib.gz ] && zcat "$d/abstract"/*.lib.gz > "gate/fullchip/${n}.lib"
done
ls gate/fullchip | head -5
ls gate/fullchip | wc -l
