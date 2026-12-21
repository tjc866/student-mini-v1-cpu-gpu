#!/usr/bin/env bash
# q22 流水线：RTL dump → trace → 门级（q22_requantize_int8_pipe.v）比对
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/q22pipe-gate.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
RTL=$ROOT/sources/shared/rtl

echo "=== Verilator q22 pipe $(date '+%T') ===" | tee -a "$LOG"
cd "$ROOT/gate" || exit 1
rm -rf q22tb_obj
timeout -k 10 600 verilator --cc --exe --build -Wno-fatal -Wno-lint \
    --top-module q22_requantize_int8_pipe -Mdir q22tb_obj -CFLAGS "-O2" \
    "$RTL/q22_requantize_int8_pipe.sv" "$ROOT/gate/tb_q22pipe.cpp" -o tb_q22pipe \
    > "$ROOT/gate/logs/q22tb-build.log" 2>&1
echo "build rc=$?" | tee -a "$LOG"
[ -x q22tb_obj/tb_q22pipe ] && timeout -k 5 300 q22tb_obj/tb_q22pipe "$ROOT/cpu/vectors/tb_vec.hex" "$ROOT/gate/q22dump.txt" 2>&1 | tail -2 | tee -a "$LOG" || tail -8 "$ROOT/gate/logs/q22tb-build.log" | tee -a "$LOG"

python3 - <<'PY' | tee -a "$LOG"
from pathlib import Path
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
IN=[('rst_ni',1),('value_q22_i',48),('scale_i',32)]
OUT=[('value_i8_o',8),('invalid_scale_o',1),('valid_o',1)]
lines=['L C clk_i 1']+[f'L I {n} {w}' for n,w in IN]+[f'L O {n} {w}' for n,w in OUT]
last_i=last_o=None; cyc=0; n=0
for raw in Path(f'{ROOT}/gate/q22dump.txt').read_text().splitlines():
    p=raw.split()
    if len(p)!=6: continue
    cyc=int(p[0]); v=int(p[1]); sc=int(p[2]); o=int(p[3]); inv=int(p[4]); vld=int(p[5])
    n+=1
    vin=0
    for name,w in IN:
        x={'rst_ni':1,'value_q22_i':v,'scale_i':sc}[name]
        vin=(vin<<w)|(x&((1<<w)-1))
    vout=0
    for name,w in OUT:
        x={'value_i8_o':o,'invalid_scale_o':inv,'valid_o':vld}[name]
        vout=(vout<<w)|(x&((1<<w)-1))
    if vin!=last_i: lines.append(f'I {cyc} {vin:x}'); last_i=vin
    if vout!=last_o: lines.append(f'O {cyc} {vout:x}'); last_o=vout
lines.append(f'E {cyc+1}')
Path(f'{ROOT}/gate/q22.trace').write_text('\n'.join(lines)+'\n')
print('trace lines',len(lines),'cycles',n)
PY

echo "=== gatesim compile + run $(date '+%T') ===" | tee -a "$LOG"
rm -rf q22prog; mkdir -p q22prog
python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
    --liberty "$LIB" --netlist "$ROOT/gate/unit/q22_requantize_int8_pipe.v" \
    --top q22_requantize_int8_pipe --out "$ROOT/gate/q22prog" \
    > "$ROOT/gate/logs/q22pipe-compile.log" 2>&1
echo "compile rc=$?" | tee -a "$LOG"
tail -2 "$ROOT/gate/logs/q22pipe-compile.log" | tee -a "$LOG"
rm -rf q22out; mkdir -p q22out
timeout -k 10 900 "$ROOT/gate/work/gatesim" "$ROOT/gate/q22prog/program.txt" \
    "$ROOT/gate/q22prog/saifmap.txt" "$ROOT/gate/q22.trace" "$ROOT/gate/q22out" \
    --mismatch-log 3 2>&1 | tail -2 | tee -a "$LOG"
