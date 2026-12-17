#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== data_mem_grain0 block (current cut) ==="
grep -n -A10 '// Memory data_mem_grain0' gate/soc/sim_baseline_cut.v | head -14 | cut -c1-140
echo "=== data_mem_grain4 ==="
grep -n -A10 '// Memory data_mem_grain4' gate/soc/sim_baseline_cut.v | head -12 | cut -c1-140
