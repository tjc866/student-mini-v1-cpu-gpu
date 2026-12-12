#!/usr/bin/env bash
# 把布线后的 CPU 顶层网表 + 25 个 ROM bank 编译成 gatesim 程序。
# 产物：gate/work/program/{program.txt,saifmap.txt,summary.json}
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
GATE=$ROOT/gate
mkdir -p "$GATE/netlist" "$GATE/logs" "$GATE/work/program"

LIB=$(ls "$HOME"/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib 2>/dev/null | head -1)
[ -n "$LIB" ] || { echo "找不到 sky130 liberty，先执行 volare enable --pdk sky130"; exit 1; }

echo "=== 解压网表 ==="
gunzip -c physical/cpu/top/6_final.v.gz > "$GATE/netlist/top.v"
n=0
for d in physical/cpu/rom-bank-*; do
    b=$(basename "$d")
    gunzip -c "$d/6_final.v.gz" > "$GATE/netlist/$b.v" && n=$((n+1))
done
echo "顶层 + $n 个 ROM bank"

echo "=== 编译 gatesim 程序 ==="
CMD=(python3 sources/scripts/student_mini_gatesim.py compile
     --liberty "$LIB" --netlist "$GATE/netlist/top.v"
     --top cpu_student_mini_physical_top_asic
     --out "$GATE/work/program"
     --macro-model "$GATE/models/vortex_sp_32x1024_w4.v")
for d in physical/cpu/rom-bank-*; do
    b=$(basename "$d")
    CMD+=(--module-netlist "student_mini_cpu_rom_bank_${b##*-}=$GATE/netlist/$b.v")
done
"${CMD[@]}" > "$GATE/logs/gatesim-compile.log" 2>&1
RC=$?
echo "rc=$RC"
python3 -c "import json,sys;d=json.load(open('$GATE/work/program/summary.json'));print('nets=%d elements=%d flops=%d macros=%d undriven=%d'%(d['nets'],d['elements'],d['flops'],d['macros'],d['undriven_nets']))" 2>/dev/null || tail -5 "$GATE/logs/gatesim-compile.log"
exit $RC
