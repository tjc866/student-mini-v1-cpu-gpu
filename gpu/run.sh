#!/usr/bin/env bash
# GPU 链一键仿真：编译 w8a8_lane 并跑 4741 条向量（复用 CPU 链的向量文件）。
#
#   bash gpu/run.sh          # 仿真
#   bash gpu/run.sh syn      # 用 yosys 估一下综合规模
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
RTL="$ROOT/sources/shared/rtl"
MODE="${1:-sim}"

say()  { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }
fail() { printf '\n\033[31m失败：%s\033[0m\n' "$*" >&2; exit 1; }

need_verilator() {
    command -v verilator >/dev/null 2>&1 || fail "没有 verilator"
    command -v make >/dev/null 2>&1 || fail "没有 make"
    command -v g++ >/dev/null 2>&1 || fail "没有 g++"
}

run_sim() {
    need_verilator
    say "编译并运行 w8a8_lane"
    cd "$ROOT" || fail "进不去 $ROOT"
    rm -rf gpu/obj_dir_lane
    verilator --binary --timing -Wno-fatal \
        --Mdir gpu/obj_dir_lane --top-module tb_w8a8_lane -o tb_lane \
        gpu/tb/tb_w8a8_lane.sv gpu/rtl/w8a8_lane.sv \
        "$ROOT/sources/third_party/src/vortex/hw/rtl/core/int32_scale_to_q5_11_pipe.sv" \
        "$RTL/fp32_scale_check.sv" \
        "$ROOT/sources/third_party/src/vortex/hw/rtl/core/q22_requantize_int8_pipe.sv" 2>&1 | tee /tmp/verilator_lane.log \
        || fail "verilator 编译失败，日志 /tmp/verilator_lane.log"
    ./gpu/obj_dir_lane/tb_lane 2>&1 | tee /tmp/tb_lane.log \
        || { echo "FAIL — 见 /tmp/tb_lane.log"; exit 1; }
}

run_syn() {
    command -v yosys >/dev/null 2>&1 || fail "没有 yosys"
    say "yosys 综合（只估规模，不做物理）"
    cd "$ROOT" || fail "进不去 $ROOT"
    yosys -p "
        read_verilog -sv gpu/rtl/w8a8_lane.sv
        read_verilog -sv $RTL/int32_scale_to_q5_11.sv
        read_verilog -sv $RTL/fp32_scale_check.sv
        read_verilog -sv $RTL/q22_requantize_int8.sv
        synth -top w8a8_lane
        stat
    " 2>&1 | tee /tmp/lane_syn.log | tail -40
}

case "$MODE" in
    sim) run_sim ;;
    syn) run_syn ;;
    *) echo "用法：bash $0 [sim|syn]"; exit 2 ;;
esac
