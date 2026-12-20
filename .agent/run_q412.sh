#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
export PATH="$HOME/tools/verilator-5.040/bin:$PATH"
cd "$ROOT" || exit 1
verilator --binary --timing -Wno-fatal -Icpu/vectors --Mdir cpu/q412_rtl/obj_dir \
  --top-module tb_q4_12 -o tb_q4_12 cpu/q412_rtl/tb_q4_12.sv \
  cpu/q412_rtl/int32_scale_to_q4_12.sv sources/shared/rtl/fp32_scale_check.sv > /tmp/q412_verilate.log 2>&1
echo "verilate rc=$?"
tail -3 /tmp/q412_verilate.log
./cpu/q412_rtl/obj_dir/tb_q4_12 2>&1 | tail -3
