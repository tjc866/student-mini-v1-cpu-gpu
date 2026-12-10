#!/usr/bin/env bash
# 部署寄存式 ack 的 w8a8_mmio：先跑单元向量，再跑真机探针。
#
# 用法：bash cpu/step_fix_ack.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
say() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

say "1/3 部署新的 w8a8_mmio.sv"
cp -v "$ROOT/cpu/rtl/w8a8_mmio.sv" "$ROOT/sources/shared/rtl/w8a8_mmio.sv" || exit 1

say "2/3 单元向量（约 1 分钟）：确认改 ack 后功能没坏"
bash "$ROOT/cpu/run.sh" mmio
RC=$?
if [ $RC -ne 0 ]; then
    echo "单元向量失败 —— 先别跑真机，把上面输出贴回来"
    exit $RC
fi

say "3/3 真机探针（约 18 分钟）"
bash "$ROOT/cpu/step_probe2.sh"
