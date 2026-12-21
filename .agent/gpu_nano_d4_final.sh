#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
APP=$VX/build/tests/regression/nano
MK=$VX/tests/regression/nano/Makefile
LOG=$ROOT/gate/logs/gpu-nano-d4-final.txt
: > "$LOG"
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$VX/build" || exit 1

run_one() {
  local label="$1"
  echo "=== $label ===" | tee -a "$LOG"
  make -C tests/regression/nano clean >/dev/null 2>&1
  CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" make -C tests/regression/nano > /tmp/nano_mk.log 2>&1
  echo "make rc=$?" | tee -a "$LOG"
  cd "$APP" || return 1
  LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" VORTEX_DRIVER=rtlsim \
    timeout -k 10 2400 ./nano 2>&1 | grep -E "status=|tokens:|PERF|DONE" | tail -5 | tee -a "$LOG"
  cd "$VX/build" || return 1
}

# 1) 指令版（Makefile 现在默认带 -DCOURSE_W8A8_INSTR）
run_one "instruction"
# 2) 软件基线：临时去掉成交开关
cp "$MK" /tmp/nano_mk_backup
sed -i 's/^VX_CFLAGS += -DCOURSE_W8A8_INSTR/# VX_CFLAGS += -DCOURSE_W8A8_INSTR/' "$MK"
run_one "software-baseline"
cp /tmp/nano_mk_backup "$MK"
echo "=== done; Makefile restored ==="
