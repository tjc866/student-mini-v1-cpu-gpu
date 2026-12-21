#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LOG=$ROOT/gate/logs/resyn-test.txt
: > "$LOG"
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cd "$ROOT/gate/unit" || exit 1
cat > /tmp/resyn.ys <<EOT
read_verilog $ROOT/gate/unit/w8a8_mmio_pipe5.v
hierarchy -top w8a8_mmio
opt_clean
write_verilog -noattr $ROOT/gate/unit/w8a8_mmio_resyn.v
EOT
timeout -k 10 600 yosys /tmp/resyn.ys > "$ROOT/gate/logs/resyn.log" 2>&1
echo "yosys rc=$?" | tee -a "$LOG"
grep -c "^  assign" "$ROOT/gate/unit/w8a8_mmio_resyn.v" | tee -a "$LOG"

cd "$ROOT/gate" || exit 1
rm -rf prog-resyn; mkdir -p prog-resyn
timeout -k 10 1200 python3 "$ROOT/sources/scripts/student_mini_gatesim.py" compile \
    --liberty "$LIB" --netlist "$ROOT/gate/unit/w8a8_mmio_resyn.v" --top w8a8_mmio \
    --out "$ROOT/gate/prog-resyn" 2>&1 | tail -1 | tee -a "$LOG"
rm -rf out-resyn; mkdir -p out-resyn
timeout -k 10 1200 "$ROOT/gate/work/gatesim" prog-resyn/program.txt prog-resyn/saifmap.txt \
    vecmmio_pipe2.trace out-resyn 2>&1 | tail -1 | tee -a "$LOG"
