#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
echo "=== F lines referencing D net _002129_ (id 22547) ==="
grep -n ' 22547 ' gate/work/program-soc-orig2/program.txt | head -4 | cut -c1-160
echo "=== gatesim names for regNext bits (dBus) ==="
grep -n 'dBusWishbone_DAT_MISO_regNext' gate/work/program-soc-orig2/names.txt | head -3 | cut -c1-90
echo "=== F lines count / sample format ==="
grep -c '^F ' gate/work/program-soc-orig2/program.txt
grep '^F ' gate/work/program-soc-orig2/program.txt | head -2
