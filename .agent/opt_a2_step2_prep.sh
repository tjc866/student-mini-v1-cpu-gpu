#!/usr/bin/env bash
# Prepare all derived scripts for the optimized 1000-question whole-chip netlist (no heavy work).
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1

# P&R tcl (from the nano fast tcl)
sed -e 's|soc_nano_synth_clean.v|soc_opt_synth_clean.v|' \
    -e 's|unit_nano.v|unit_opt.v|' \
    -e 's|timing_nano_max.rpt|timing_opt_max.rpt|' \
    -e 's|timing_nano_min.rpt|timing_opt_min.rpt|' \
    gate/pnr/nano14_fast.tcl > gate/pnr/opt14_fast.tcl

# strip always-block script
sed -e 's|soc_nano_synth.v|soc_opt_synth.v|' \
    -e 's|soc_nano_synth_clean.v|soc_opt_synth_clean.v|' \
    .agent/nano_strip_soc_always.py > .agent/opt_strip_soc_always.py

# P&R launcher
sed -e 's|nano14_fast.tcl|opt14_fast.tcl|' \
    -e 's|pnr-nano14.log|pnr-opt14.log|' \
    .agent/nano_a35_pnr_fast.sh > .agent/opt_a2_pnr.sh

# fix macro pins
sed -e 's|soc_nano_synth_clean.v|soc_opt_synth_clean.v|' \
    -e 's|gate/pnr/unit_nano.v|gate/pnr/unit_opt.v|' \
    -e 's|gate/pnr/unit_nano_fixed.v|gate/pnr/unit_opt_fixed.v|' \
    .agent/nano_fix_macro_pin_nc.py > .agent/opt_fix_macro_pin_nc.py

# init list parser
sed -e 's|gate/soc/init_nano.txt|gate/soc/init_opt.txt|' \
    -e 's|gate/soc/init_list_nano.txt|gate/soc/init_list_opt.txt|' \
    .agent/nano_parse_init.py > .agent/opt_parse_init.py

# gatesim compile
sed -e 's|unit_nano_fixed.v|unit_opt_fixed.v|' \
    -e 's|program-nano|program-opt|g' \
    -e 's|init_list_nano.txt|init_list_opt.txt|' \
    -e 's|gatesim-compile-nano.log|gatesim-compile-opt.log|' \
    .agent/nano_a35_compile.sh > .agent/opt_a2_compile.sh

# replay script
sed -e 's|program-nano|program-opt|g' \
    -e 's|soc_trace_nano.txt|soc_trace_opt.txt|' \
    -e 's|out-nano|out-opt|g' \
    -e 's|gatesim-nano.log|gatesim-opt.log|' \
    .agent/nano_a35_replay.sh > .agent/opt_a2_replay.sh

# trace patch for the dc2ccfbd build
sed 's|sources/build/student-mini/native-cpu/679de991edd2ae265faea71960dd9d2e6db30c855be7363fa19f84d803999998|sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe|' \
    .agent/nano_a35_trace_patch.py > .agent/opt_a2_trace_patch.py

chmod +x .agent/opt_a2_pnr.sh .agent/opt_a2_compile.sh .agent/opt_a2_replay.sh
echo "prep2 done"
ls -la gate/pnr/opt14_fast.tcl .agent/opt_*.py .agent/opt_*.sh | head -20
