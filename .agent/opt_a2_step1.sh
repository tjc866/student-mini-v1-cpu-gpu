#!/usr/bin/env bash
# A2 优化后整芯片 (dc2ccfbd) : cut DFI + grain->quad + synth
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
NANO=sources/build/student-mini/native-cpu/679de991edd2ae265faea71960dd9d2e6db30c855be7363fa19f84d803999998
OPT=sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe
sed "s|$NANO|$OPT|; s|sim_nano_cut.v|sim_opt_cut.v|g" .agent/nano_a35_cut.py > .agent/opt_a2_cut.py
python3 .agent/opt_a2_cut.py || exit 1
sed "s|sim_nano_cut.v|sim_opt_cut.v|g" .agent/nano_grain_merge_litex_style.py > .agent/opt_grain_merge.py
python3 .agent/opt_grain_merge.py || exit 1
sed -e "s|sim_nano_cut.v|sim_opt_cut.v|g" \
    -e "s|soc_nano_synth.v|soc_opt_synth.v|g" \
    -e "s|init_nano.txt|init_opt.txt|g" \
    -e "s|soc-nano-synth.log|soc-opt-synth.log|g" \
    -e "s|nano_synth.ys|opt_synth.ys|g" \
    -e "s|$NANO|$OPT|g" .agent/nano_a35_synth.sh > .agent/opt_a2_synth.sh
chmod +x .agent/opt_a2_synth.sh
echo "prep done; start synth"
bash .agent/opt_a2_synth.sh
