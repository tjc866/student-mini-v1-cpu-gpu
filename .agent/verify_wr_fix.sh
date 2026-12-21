#!/usr/bin/env bash
# 修复后：Verilator 向量 → 综合 → gatesim 比对
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/fix-wr-verify.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
RTL=$ROOT/sources/shared/rtl
OR=$ROOT/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad
export LD_LIBRARY_PATH="$HOME/tools/spdlog115/lib:${LD_LIBRARY_PATH:-}"

echo "=== 1) Verilator 4741 向量 $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate" || exit 1
rm -rf vec_pipe2_obj
timeout -k 10 900 verilator --cc --exe --build -Wno-fatal -Wno-lint \
    --top-module w8a8_mmio -Mdir vec_pipe2_obj -CFLAGS "-O2" \
    "$RTL/w8a8_mmio.sv" "$RTL/int32_scale_to_q5_11_pipe.sv" "$RTL/fp32_scale_check.sv" \
    "$RTL/q22_requantize_int8_pipe.sv" "$ROOT/gate/tb_vec_mmio.cpp" -o tb_vec_mmio \
    > "$ROOT/gate/logs/vec-pipe2-build.log" 2>&1
echo "build rc=$?" | tee -a "$LOG"
timeout -k 10 900 vec_pipe2_obj/tb_vec_mmio "$ROOT/cpu/vectors/tb_vec.hex" "$ROOT/gate/vecmmio_pipe2_dump.txt" 2>&1 | tail -2 | tee -a "$LOG"

echo "=== 2) 转轨迹 + 综合 $(date '+%T') ===" | tee -a "$LOG"
python3 rtldump2trace.py "$ROOT/gate/vecmmio_pipe2_dump.txt" "$ROOT/gate/vecmmio_pipe2.trace" 2>&1 | tail -1 | tee -a "$LOG"
cd "$ROOT/gate/unit" || exit 1
timeout -k 10 900 yosys /tmp/pipe5.ys > "$ROOT/gate/logs/pipe5-synth.log" 2>&1
echo "synth rc=$?" | tee -a "$LOG"
grep -E "Number of cells" "$ROOT/gate/logs/pipe5-synth.log" | tail -2 | tee -a "$LOG"

echo "=== 3) gatesim 比对 $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate" || exit 1
rm -rf unit-program-pipe5syn; mkdir -p unit-program-pipe5syn
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
    --liberty "$LIB" --netlist "$ROOT/gate/unit/w8a8_mmio_pipe5.v" --top w8a8_mmio \
    --out "$ROOT/gate/unit-program-pipe5syn" > "$ROOT/gate/logs/unit-compile-pipe5syn.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
rm -rf "$ROOT/gate/out-pipe5syn"; mkdir -p "$ROOT/gate/out-pipe5syn"
timeout -k 10 3600 "$ROOT/gate/work/gatesim" "$ROOT/gate/unit-program-pipe5syn/program.txt" \
    "$ROOT/gate/unit-program-pipe5syn/saifmap.txt" "$ROOT/gate/vecmmio_pipe2.trace" \
    "$ROOT/gate/out-pipe5syn" > "$ROOT/gate/logs/diag-synth-gate-replay.log" 2>&1
echo "replay rc=$?" | tee -a "$LOG"
tail -1 "$ROOT/gate/logs/diag-synth-gate-replay.log" | tee -a "$LOG"

echo "=== 4) 快速 STA $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT" || exit 1
timeout -k 10 300 "$OR" -no_init -exit "$ROOT/gate/sta_pipe4.tcl" > "$ROOT/gate/logs/sta-pipe5-raw.log" 2>&1
grep -E "slack|data arrival" "$ROOT/gate/pnr/sta_pipe5.rpt" 2>/dev/null | head -6 | tee -a "$LOG"
