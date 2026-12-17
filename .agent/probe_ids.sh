#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== names for 1633..1635, 93319 ==="
grep -E '^(1633|1634|1635|93319) ' gate/work/program-soc-orig2/names.txt | head -6
echo "=== elements touching 93319 ==="
grep -n ' 93319 ' gate/work/program-soc-orig2/program.txt | head -4 | cut -c1-140
