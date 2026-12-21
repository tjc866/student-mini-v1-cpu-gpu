#!/usr/bin/env bash
LIB=$(ls ~/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
echo "LIB=$LIB"
grep -n 'sky130_fd_sc_hd__a31oi_1' "$LIB" | head -3
awk '/cell \("sky130_fd_sc_hd__a31oi_1"\)/{f=1} f&&/function/{print; f=0}' "$LIB" | head -3
awk '/cell \("sky130_fd_sc_hd__a311oi_1"\)/{f=1} f&&/function/{print; f=0}' "$LIB" | head -3
echo "=== a311oi pins ==="
awk '/cell \("sky130_fd_sc_hd__a311oi_1"\)/{f=1} f&&/pin \(/{print} f&&/cell \("sky130_fd_sc_hd__a311oi_2/{exit}' "$LIB" | head -12
