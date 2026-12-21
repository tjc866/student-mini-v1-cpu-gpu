#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
L=gate/logs/pnr-gpupipe-raw.log
wc -l "$L"
echo "--- stage markers:"
grep -nE 'global_route|detailed_route|repair_design|repair_timing|ANTENNA|estimate_parasitics|clock_tree|repair_antennas' "$L" | head -30
echo "--- last 3:"
tail -3 "$L"
