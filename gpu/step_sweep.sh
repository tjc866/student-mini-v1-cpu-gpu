#!/usr/bin/env bash
# 指数扫描：2^-16..2^16 × 8 个值，共 264 条。10 秒一轮，用来快速定位算术 bug。
#
# 用法：bash gpu/step_sweep.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RTL="$ROOT/sources/shared/rtl"
export PATH="$HOME/tools/verilator-5.040/bin:$PATH"

cd "$ROOT" || exit 1
python3 gpu/tools/gen_sweep.py || exit 1

rm -rf gpu/obj_dir_sweep
verilator --binary --timing -Wno-fatal \
    --Mdir gpu/obj_dir_sweep --top-module tb_sweep -o tb_sweep \
    gpu/tb/tb_sweep.sv gpu/rtl/w8a8_lane.sv \
    "$RTL/int32_scale_to_q5_11.sv" "$RTL/fp32_scale_check.sv" "$RTL/q22_requantize_int8.sv" \
    2>&1 | tail -3 || exit 1

./gpu/obj_dir_sweep/tb_sweep
