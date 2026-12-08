#!/usr/bin/env bash
# CPU 链的一键检查。
#
#   bash .../cpu/run.sh          # 金标：C 与 Python 逐位比对（默认）
#   bash .../cpu/run.sh tb       # 单元：把向量喂给两个现成 RTL 模块
#   bash .../cpu/run.sh mmio     # 包装：把向量喂给 MMIO 从设备（走寄存器）
#   bash .../cpu/run.sh split    # 分流：Wishbone 地址译码 + mux
#   bash .../cpu/run.sh fw       # 固件：把函数绑到窗口，测回退（host gcc，无需 RISC-V）
#
# 每条命令都会自己装缺的工具（会要一次 sudo 密码）。
# 成功时最后一行是 PASS，失败时把最后 20 行贴回来即可。
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
BUILD="$HERE/model/build"
LOG="$HERE/model/c_harness.log"
MODE="${1:-check}"

RTL="$ROOT/sources/shared/rtl"

say()  { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }
fail() { printf '\n\033[31m失败：%s\033[0m\n' "$*" >&2; exit 1; }

have_headers() {
    printf '#include <stdint.h>\n#include <stdio.h>\nint main(void){return 0;}\n' \
        | gcc -x c -fsyntax-only - 2>/dev/null
}

ensure_gcc() {
    say "1/4 检查 gcc"
    if command -v gcc >/dev/null 2>&1; then
        echo "已安装：$(gcc --version | head -1)"
    else
        echo "没有 gcc，开始安装（会要求输入你的 Ubuntu 密码，输入时不显示）"
        sudo apt-get update || fail "apt-get update 失败，把上面的输出贴回来"
        sudo apt-get install -y gcc libc6-dev || fail "apt-get install gcc 失败"
        command -v gcc >/dev/null 2>&1 || fail "装完了但找不到 gcc"
        echo "已安装：$(gcc --version | head -1)"
    fi
    # 只装 gcc 不装 libc6-dev 时，会报 stdint.h: No such file or directory
    if ! have_headers; then
        echo "缺 C 标准库头文件（libc6-dev），开始安装"
        sudo apt-get update || fail "apt-get update 失败"
        sudo apt-get install -y libc6-dev || fail "libc6-dev 安装失败"
        have_headers || fail "装了 libc6-dev 仍缺头文件，把 gcc -v 的输出贴回来"
        echo "标准库头文件已就绪"
    fi
}

ensure_sim_tools() {
    say "1/4 检查 verilator"
    if command -v verilator >/dev/null 2>&1; then
        echo "已安装：$(verilator --version)"
    else
        echo "没有 verilator，开始安装（apt 会带上一批依赖，可能需要几分钟）"
        sudo apt-get update || fail "apt-get update 失败"
        sudo apt-get install -y verilator || fail "verilator 安装失败"
        command -v verilator >/dev/null 2>&1 || fail "装完了但找不到 verilator"
        echo "已安装：$(verilator --version)"
    fi

    say "2/4 检查 make 与 g++"
    if ! command -v make >/dev/null 2>&1 || ! command -v g++ >/dev/null 2>&1; then
        echo "缺 make 或 g++（verilator 要用它们编译生成的 C++ 模型），安装 build-essential"
        sudo apt-get update || fail "apt-get update 失败"
        sudo apt-get install -y build-essential || fail "build-essential 安装失败"
        command -v make >/dev/null 2>&1 || fail "装了 build-essential 仍然找不到 make"
        command -v g++  >/dev/null 2>&1 || fail "装了 build-essential 仍然找不到 g++"
    fi
    echo "make: $(make --version | head -1)"

    say "3/4 生成 testbench 向量"
    python3 "$HERE/model/emit_tb.py" || fail "向量生成失败"
    mkdir -p "$BUILD"
}

run_check() {
    mkdir -p "$BUILD"
    ensure_gcc

    say "2/4 编译 C 校验器"
    if ! gcc -O2 -I "$ROOT/sources/software" -I "$ROOT/sources/software/include" \
            "$HERE/model/c_harness.c" "$ROOT/sources/software/operator_scalar.c" \
            -o "$BUILD/c_harness" 2>&1 | tee "$BUILD/compile.log"; then
        fail "编译失败，看 $BUILD/compile.log"
    fi

    say "3/4 用 4741 条向量比对 C 与 Python 模型"
    if ! "$BUILD/c_harness" "$HERE/vectors/w8a8_vectors.txt" 2>&1 | tee "$LOG"; then
        status=1
    else
        status=0
    fi

    say "4/4 结论"
    if [ "$status" -eq 0 ]; then
        echo "PASS — C 与 Python 模型逐位一致"
        echo "日志：$LOG"
    else
        echo "FAIL — 有对不上的向量（前 20 条见上面），日志：$LOG"
        exit 1
    fi
}

run_tb() {
    ensure_sim_tools
    say "4/4 编译并运行单元 testbench"
    cd "$HERE" || fail "进不去 $HERE"
    rm -rf obj_dir_tb
    if ! verilator --binary --timing -Wno-fatal -Ivectors \
            --Mdir obj_dir_tb --top-module tb_w8a8 -o tb_w8a8 \
            rtl/tb_w8a8.sv \
            "$RTL/int32_scale_to_q5_11.sv" \
            "$RTL/fp32_scale_check.sv" \
            "$RTL/q22_requantize_int8.sv" 2>&1 | tee "$BUILD/verilator_tb.log"; then
        fail "verilator 编译失败，看 model/build/verilator_tb.log"
    fi
    if ! ./obj_dir_tb/tb_w8a8 2>&1 | tee "$BUILD/tb.log"; then
        echo "FAIL — RTL 与金标不一致，日志：model/build/tb.log"
        exit 1
    fi
    echo "日志：model/build/tb.log"
}

run_mmio() {
    ensure_sim_tools
    say "4/4 编译并运行 MMIO testbench"
    cd "$HERE" || fail "进不去 $HERE"
    rm -rf obj_dir_mmio
    if ! verilator --binary --timing -Wno-fatal -Ivectors \
            --Mdir obj_dir_mmio --top-module tb_w8a8_mmio -o tb_mmio \
            rtl/tb_w8a8_mmio.sv rtl/w8a8_mmio.sv \
            "$RTL/int32_scale_to_q5_11.sv" \
            "$RTL/fp32_scale_check.sv" \
            "$RTL/q22_requantize_int8.sv" 2>&1 | tee "$BUILD/verilator_mmio.log"; then
        fail "verilator 编译失败，看 model/build/verilator_mmio.log"
    fi
    if ! ./obj_dir_mmio/tb_mmio 2>&1 | tee "$BUILD/tb_mmio.log"; then
        echo "FAIL — MMIO 包装与金标不一致，日志：model/build/tb_mmio.log"
        exit 1
    fi
    echo "日志：model/build/tb_mmio.log"
}

run_split() {
    ensure_sim_tools
    say "4/4 编译并运行 Wishbone 分流 testbench"
    cd "$HERE" || fail "进不去 $HERE"
    rm -rf obj_dir_split
    if ! verilator --binary --timing -Wno-fatal -Ivectors \
            --Mdir obj_dir_split --top-module tb_wb_split2 -o tb_split \
            rtl/tb_wb_split2.sv rtl/wb_split2.sv 2>&1 | tee "$BUILD/verilator_split.log"; then
        fail "verilator 编译失败，看 model/build/verilator_split.log"
    fi
    if ! ./obj_dir_split/tb_split 2>&1 | tee "$BUILD/tb_split.log"; then
        echo "FAIL — 分流逻辑不对，日志：model/build/tb_split.log"
        exit 1
    fi
    echo "日志：model/build/tb_split.log"
}

run_fw() {
    mkdir -p "$BUILD"
    ensure_gcc
    say "编译并运行固件绑定测试"
    if ! gcc -O2 -DCOURSE_W8A8_MOCK \
            -I "$ROOT/sources/software" -I "$ROOT/sources/software/include" -I "$HERE/fw" \
            "$HERE/fw/test_promotion.c" "$ROOT/sources/software/operator_scalar.c" \
            -o "$BUILD/test_promotion" 2>&1 | tee "$BUILD/compile_fw.log"; then
        fail "编译失败，看 model/build/compile_fw.log"
    fi
    if ! "$BUILD/test_promotion" "$HERE/vectors/w8a8_vectors.txt" 2>&1 | tee "$BUILD/test_promotion.log"; then
        echo "FAIL — 固件绑定与金标不一致，日志：model/build/test_promotion.log"
        exit 1
    fi
    echo "日志：model/build/test_promotion.log"
}

case "$MODE" in
    check) run_check ;;
    tb)    run_tb ;;
    mmio)  run_mmio ;;
    split) run_split ;;
    fw)    run_fw ;;
    *)     echo "用法：bash $0 [check|tb|mmio|split|fw]"; exit 2 ;;
esac
