#!/usr/bin/env bash
# 4741 向量 × 布线后网表（unit_pipe5i.v）门级比对。
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/vec-netlist-pipei.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT/gate" || exit 1

echo "=== 转 gatesim 轨迹 $(date '+%T') ===" | tee -a "$LOG"
python3 rtldump2trace.py "$ROOT/gate/vecmmio_pipe2_dump.txt" "$ROOT/gate/vecmmio_pipe2.trace" 2>&1 | tail -2 | tee -a "$LOG"

echo "=== 编译网表程序 $(date '+%T') ===" | tee -a "$LOG"
rm -rf "$ROOT/gate/unit-program-pipei"; mkdir -p "$ROOT/gate/unit-program-pipei"
timeout -k 10 1800 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
    --liberty "$LIB" --netlist "$ROOT/gate/pnr/unit_pipe5i.v" --top w8a8_mmio \
    --out "$ROOT/gate/unit-program-pipei" > "$ROOT/gate/logs/unit-compile-pipei.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
tail -3 "$ROOT/gate/logs/unit-compile-pipei.log" | tee -a "$LOG"

echo "=== 回放比对 $(date '+%T') ===" | tee -a "$LOG"
rm -rf "$ROOT/gate/vec-netlist-pipei-out"; mkdir -p "$ROOT/gate/vec-netlist-pipei-out"
timeout -k 10 3600 "$ROOT/gate/work/gatesim" "$ROOT/gate/unit-program-pipei/program.txt" \
    "$ROOT/gate/unit-program-pipei/saifmap.txt" "$ROOT/gate/vecmmio_pipe2.trace" \
    "$ROOT/gate/vec-netlist-pipei-out" > "$ROOT/gate/logs/vec-netlist-pipei-replay.log" 2>&1
echo "replay rc=$?" | tee -a "$LOG"
python3 - <<'PY'
import json
d=json.load(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/vec-netlist-pipei-out/gatesim.json'))
for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle'):
    print(f'  {k} = {d.get(k)}')
PY
