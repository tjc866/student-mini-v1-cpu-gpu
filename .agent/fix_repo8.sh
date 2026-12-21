#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
git add -f gate/pnr/final_route.tcl gate/pnr/gr_spef.tcl gate/pnr/mk_spef.tcl \
    gate/pnr/power.tcl gate/pnr/power2.tcl gate/pnr/timing_gr_max.rpt \
    gate/pnr/timing_gr_spef_max.rpt gate/pnr/unit_final.v 2>/dev/null
git commit -q -m "保存时序优化后的 P&R 脚本与产物（布线脚本/SPEF脚本/布线后网表）" 2>&1 | tail -2
git log --oneline -2
echo "=== 最终状态 ==="
git status --short | head -6
echo "files=$(git ls-files | wc -l)"
