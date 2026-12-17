#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== /tmp/soc_cut.il exists? ==="
ls -l /tmp/soc_cut.il 2>/dev/null | cut -c1-60
echo "=== storage memory cell in RTLIL ==="
ln=$(grep -n 'cell \$mem_v2 \\storage$' /tmp/soc_cut.il 2>/dev/null | head -1 | cut -d: -f1)
echo "line=$ln"
if [ -n "$ln" ]; then
  sed -n "${ln},$((ln+30))p" /tmp/soc_cut.il | grep -E 'RD_PORTS|WR_PORTS|SIZE|WIDTH|RD_CLK_ENABLE|connect .RD_ADDR' | head -8
fi
