#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
IL=/tmp/soc_cut.il
for name in data_mem_grain0 tag_mem RegFilePlugin_regFile; do
  ln=$(grep -n "cell \$mem_v2 .*${name}\$" "$IL" | head -1 | cut -d: -f1)
  echo "== $name line $ln"
  if [ -n "$ln" ]; then sed -n "${ln},$((ln+30))p" "$IL" | grep -E 'RD_CLK_ENABLE|RD_PORTS|SIZE|WIDTH|RD_ADDR|RD_CLK ' | head -6; fi
done
