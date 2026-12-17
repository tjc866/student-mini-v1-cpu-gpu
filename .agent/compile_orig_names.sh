#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
LIB=$(ls $HOME/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
rm -rf gate/work/program-soc-orig && mkdir -p gate/work/program-soc-orig
timeout -k 10 3000 python3 sources/scripts/student_mini_gatesim.py compile \
  --liberty "$LIB" --netlist gate/soc/soc_baseline_synth_clean.v --top sim \
  --out gate/work/program-soc-orig --macro-model gate/models/vortex_sp_32x1024_w4.v \
  > gate/logs/gatesim-compile-soc-orig.log 2>&1
echo "compile_rc=$?"
ls -l gate/work/program-soc-orig | cut -c1-60
echo "=== names with uart/serial/storage/dbus ==="
grep -E 'uart_tx_fifo|serial_source_data|storage|dbus_dat_w' gate/work/program-soc-orig/names.txt | head -20 | cut -c1-100
