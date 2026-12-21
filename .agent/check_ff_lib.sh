#!/usr/bin/env bash
LIB=$(ls ~/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib | head -1)
echo "=== dfrtp_1 的 ff 组 ==="
awk '/cell \("sky130_fd_sc_hd__dfrtp_1"\)/{f=1} f{print} f&&/^  }/{exit}' "$LIB" | head -60
echo "=== dfrtp_2/4 等 ==="
grep -n 'cell ("sky130_fd_sc_hd__dfrtp' "$LIB" | head -5
