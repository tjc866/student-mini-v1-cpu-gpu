#!/usr/bin/env bash
# v2：每次调用只 3 次总线访问（写 LO、写 SCALE、读 RESULT）。
# 依次验证：固件主控测试 -> 硬件单元向量 -> 真机 1000 题。
#
# 用法：bash cpu/step_v2.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

say "1/3 部署固件头文件与 RTL"
sed 's|#include "include/operator_scalar.h"|#include "operator_scalar.h"|' \
    "$ROOT/cpu/fw/w8a8_mmio_promotion.h" > "$ROOT/sources/software/include/w8a8_mmio_promotion.h" || exit 1
cp -v "$ROOT/cpu/rtl/w8a8_mmio.sv" "$ROOT/sources/shared/rtl/w8a8_mmio.sv" || exit 1

say "2/3 固件主控测试（秒级）"
bash "$ROOT/cpu/run.sh" fw
RC=$?
if [ $RC -ne 0 ]; then
    echo "固件测试失败 —— 停在真机之前"
    exit $RC
fi

say "3/3 真机 1000 题（约 20 分钟）"
bash "$ROOT/cpu/step_run1000.sh" both
