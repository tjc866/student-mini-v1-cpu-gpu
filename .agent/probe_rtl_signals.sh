#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
GW=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
echo "=== top-level uart_tx_fifo signals ==="
grep -oE 'wire[^;]*build_soc_coursesimsoc_uart_tx_fifo_[a-z_]+' "$GW/sim.v" | head -12
echo "=== dbus / ibus signals ==="
grep -oE 'build_soc_coursesimsoc_(dbus|ibus)_[a-z_]+' "$GW/sim.v" | sort -u | head -16
echo "=== Vsim_sim internal signal names (sample) ==="
grep -oE '__PVT__[A-Za-z0-9_]*(uart_tx_fifo|dbus)[A-Za-z0-9_]*' "$GW/obj_dir/Vsim_sim.h" | sort -u | head -16
