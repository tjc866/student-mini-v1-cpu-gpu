#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
BMK=$VX/build/tests/regression/nano/Makefile
APP=$VX/build/tests/regression/nano
LOG=$ROOT/gate/logs/gpu-nano-d4-final.txt
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cp "$BMK" /tmp/nano_bmk_backup
sed -i 's/^VX_CFLAGS += -DCOURSE_W8A8_INSTR/# VX_CFLAGS += -DCOURSE_W8A8_INSTR/' "$BMK"
grep -n 'COURSE_W8A8_INSTR' "$BMK"
cd "$VX/build" || exit 1
make -C tests/regression/nano clean >/dev/null 2>&1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" make -C tests/regression/nano > /tmp/nano_mk_sw.log 2>&1
echo "make rc=$?" | tee -a "$LOG"
cd "$APP" || exit 1
echo "=== software-baseline (build Makefile) ===" | tee -a "$LOG"
LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" VORTEX_DRIVER=rtlsim \
  timeout -k 10 2400 ./nano 2>&1 | grep -E "status=|tokens:|PERF|DONE" | tail -5 | tee -a "$LOG"
cp /tmp/nano_bmk_backup "$BMK"
echo "=== Makefile restored ==="
