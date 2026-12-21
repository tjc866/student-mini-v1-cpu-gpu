#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
RTL=$ROOT/sources/shared/rtl
LOG=$ROOT/gate/logs/scale-3c800000.txt
: > "$LOG"
echo "=== build $(date '+%T') ===" | tee -a "$LOG"
rm -rf vec_scale_obj
timeout -k 10 900 verilator --cc --exe --build -Wno-fatal -Wno-lint \
  --top-module w8a8_mmio -Mdir vec_scale_obj -CFLAGS "-O2" \
  "$RTL/w8a8_mmio.sv" "$RTL/int32_scale_to_q5_11_pipe.sv" "$RTL/fp32_scale_check.sv" \
  "$RTL/q22_requantize_int8_pipe.sv" "$ROOT/gate/tb_vec_mmio.cpp" -o tb_vec_mmio \
  > "$ROOT/gate/logs/vec-scale-build.log" 2>&1
echo "build rc=$?" | tee -a "$LOG"
ls vec_scale_obj/tb_vec_mmio >/dev/null 2>&1 || { tail -5 "$ROOT/gate/logs/vec-scale-build.log" | tee -a "$LOG"; exit 1; }
echo "=== RTL 284 vectors $(date '+%T') ===" | tee -a "$LOG"
timeout -k 10 900 vec_scale_obj/tb_vec_mmio "$ROOT/gate/vec_scale_3c800000.hex" "$ROOT/gate/vec_scale_dump.txt" 2>&1 | tail -3 | tee -a "$LOG"
python3 "$ROOT/gate/rtldump2trace.py" "$ROOT/gate/vec_scale_dump.txt" "$ROOT/gate/vec_scale.trace" 2>&1 | tail -2 | tee -a "$LOG"
echo "=== gatesim 布线后网表 $(date '+%T') ===" | tee -a "$LOG"
rm -rf out-scale; mkdir -p out-scale
timeout -k 10 900 "$ROOT/gate/work/gatesim" unit-program-final2/program.txt unit-program-final2/saifmap.txt \
  vec_scale.trace out-scale 2>&1 | tail -2 | tee -a "$LOG"
