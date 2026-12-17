#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
GW=$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
cd "$GW" || exit 1
cd "$ROOT" || exit 1
python3 .agent/patch_feq_rtldbg.py || exit 1
cd "$GW" || exit 1
timeout -k 10 900 make -C obj_dir -f Vsim.mk Vsim > /tmp/feq_relink4.log 2>&1
echo "relink_rc=$?"
grep -iE ' error' /tmp/feq_relink4.log | head -3
timeout -k 5 15 ./obj_dir/Vsim < /dev/null 2>&1 | grep -a 'RTLDBG' | head -10 | cut -c1-200
