#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
GW=$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
echo "=== gatesim names: ack/stb/cyc ==="
grep -E 'iBusWishbone_(ACK|STB|CYC)|ibus_ack|ibus_stb|ibus_cyc' "$ROOT/gate/work/program-soc-orig2/names.txt" | head -10 | cut -c1-90
echo "=== gatesim names: coursesimsoc dat_r ==="
grep -E 'coursesimsoc_dat_r' "$ROOT/gate/work/program-soc-orig2/names.txt" | head -5 | cut -c1-90
echo "=== RTL ibus ack transitions (140..210) ==="
cd "$GW" || exit 1
timeout -k 5 15 ./obj_dir/Vsim < /dev/null 2>&1 | grep -a 'RTLDBG' | awk '$2>=140 && $2<=210' | grep -a 'ib_ack=1' | head -5 | cut -c1-150
echo "(if empty: no ack in 140..210)"
timeout -k 5 15 ./obj_dir/Vsim < /dev/null 2>&1 | grep -a 'RTLDBG' | awk '$2>=140 && $2<=210' | head -3 | cut -c1-150
