#!/usr/bin/env bash
# 用 Verilator 仿真门级网表（sky130_fd_sc_hd.v 模型）+ 4741 向量 tb
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/verilator-gate.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
V=$PDK/libs.ref/sky130_fd_sc_hd/verilog
cd "$ROOT/gate" || exit 1
rm -rf gate_v_obj
timeout -k 10 900 verilator --cc --exe --build -Wno-fatal -Wno-lint -Wno-MODDUP \
    --top-module w8a8_mmio -Mdir gate_v_obj -CFLAGS "-O2" \
    -I"$V" "$ROOT/gate/unit/w8a8_mmio_pipe5.v" "$V/sky130_fd_sc_hd.v" \
    "$ROOT/gate/tb_vec_mmio.cpp" -o tb_gate \
    > "$ROOT/gate/logs/verilator-gate-build.log" 2>&1
echo "build rc=$?" | tee -a "$LOG"
if [ -x gate_v_obj/tb_gate ]; then
  timeout -k 10 900 gate_v_obj/tb_gate "$ROOT/cpu/vectors/tb_vec.hex" "$ROOT/gate/vecmmio_gate_dump.txt" 2>&1 | tail -3 | tee -a "$LOG"
else
  tail -8 "$ROOT/gate/logs/verilator-gate-build.log" | tee -a "$LOG"
fi
