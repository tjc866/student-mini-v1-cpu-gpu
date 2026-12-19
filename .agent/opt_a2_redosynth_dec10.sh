#!/usr/bin/env bash
# A2 opt: the dc2ccfbd build (2026-12-10) used the NON-pipelined w8a8 RTL.
# Use the Dec-10 versions (commit 778f1bc) of w8a8_mmio.sv + q22_requantize_int8.sv and re-synthesize.
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
mkdir -p gate/soc/rtl_778f
git show 778f1bc:sources/shared/rtl/w8a8_mmio.sv > gate/soc/rtl_778f/w8a8_mmio.sv
git show 778f1bc:sources/shared/rtl/q22_requantize_int8.sv > gate/soc/rtl_778f/q22_requantize_int8.sv
sed -e 's|sources/shared/rtl/w8a8_mmio.sv|gate/soc/rtl_778f/w8a8_mmio.sv|' \
    -e 's|sources/shared/rtl/q22_requantize_int8.sv|gate/soc/rtl_778f/q22_requantize_int8.sv|' \
    .agent/opt_a2_synth.sh > .agent/opt_a2_synth_dec10.sh
grep -n 'rtl_778f' .agent/opt_a2_synth_dec10.sh
bash .agent/opt_a2_synth_dec10.sh
