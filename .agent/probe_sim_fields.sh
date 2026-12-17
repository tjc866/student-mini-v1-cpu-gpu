#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
H=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/obj_dir/Vsim_sim.h
for n in uart_tx_fifo_wrport_we uart_tx_fifo_wrport_adr uart_tx_fifo_wrport_dat_w uart_tx_fifo_rdport_re uart_tx_fifo_rdport_adr uart_tx_fifo_rdport_dat_r uart_tx_fifo_level0 uart_tx_fifo_fifo_out_payload_data; do
  c=$(grep -c "$n" "$H")
  echo "$n : $c"
  grep -m1 "$n" "$H" | cut -c1-140
done
echo "=== VexRiscv member in Vsim_sim.h ==="
grep -n 'VexRiscv' "$H" | head -3 | cut -c1-120
echo "=== dataCache signals in Vsim_VexRiscv.h ==="
grep -n 'dataReadRspMem\|datasymbol_read' "$H" | head -4 | cut -c1-140
