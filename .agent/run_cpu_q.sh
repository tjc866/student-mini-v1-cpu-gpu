#!/usr/bin/env bash
# Run one open-question image on the CPU NanoChat RTL harness (native-cpu build).
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
export PATH="$ROOT/sources/.venv/bin:$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
cd "$ROOT" || exit 1
rm -rf sources/build/student-mini/native-cpu/85c43057db1bf9a98d391642a74963c37e47bfabcddec2371fa6eef9673cbe45
"$ROOT/sources/.venv/bin/python3" sources/scripts/run_student_mini_native_cpu.py --image-dir "$1"
