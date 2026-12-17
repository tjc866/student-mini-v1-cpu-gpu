#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
H=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/obj_dir/Vsim_sim.h
echo "=== dbus signals present ==="
for n in dbus_dat_w dbus_adr dbus_we dbus_cyc dbus_stb dbus_ack dbus_dat_r; do
  printf "%-12s %s\n" "$n" "$(grep -c "build_soc_coursesimsoc_$n" "$H")"
done
echo "=== uart signals present ==="
for n in uart_tx_fifo_wrport_we uart_tx_fifo_wrport_adr uart_tx_fifo_wrport_dat_w uart_tx_fifo_rdport_re uart_tx_fifo_rdport_adr uart_tx_fifo_rdport_dat_r uart_tx_fifo_level0 uart_tx_fifo_fifo_out_payload_data serial_source_data; do
  printf "%-40s %s\n" "$n" "$(grep -c "$n" "$H")"
done
echo "=== VexRiscv class signals ==="
V=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/obj_dir/Vsim_VexRiscv.h
grep -c 'dataReadRspMem\|dataCache_1' "$V"
grep -oE '__PVT__dataCache_1__DOT__[A-Za-z0-9_]+' "$V" | sort -u | head -12
