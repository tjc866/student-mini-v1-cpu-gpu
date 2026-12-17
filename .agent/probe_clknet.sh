#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== names for net 141 and 5 ==="
awk '$1=="141"||$1=="5"||$1=="91769"{print}' gate/work/program-soc-orig2/names.txt | head -6
echo "=== program PORT lines ==="
grep '^PORT ' gate/work/program-soc-orig2/program.txt | grep -E 'sys_clk|serial_source_data' | cut -c1-100
echo "=== how many flops use clk 141 vs 5 ==="
awk '$1=="F"{print $2}' gate/work/program-soc-orig2/program.txt | sort | uniq -c | sort -rn | head -8
