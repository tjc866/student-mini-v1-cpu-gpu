from pathlib import Path
import subprocess, os

root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
names = {}
for line in (root / 'gate/work/program-soc-orig/names.txt').open():
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]

want = []
def add(prefix, rng=None, bits=None):
    if bits is None:
        for n, i in names.items():
            if n == prefix or n.startswith(prefix):
                want.append((n, i))
    else:
        for b in range(bits):
            n = f'{prefix}[{b}]'
            if n in names:
                want.append((n, names[n]))

for p in ['build_soc_coursesimsoc_uart_tx_fifo_wrport_we',
          'build_soc_coursesimsoc_uart_tx_fifo_rdport_re',
          'build_soc_coursesimsoc_uart_tx_fifo_writable',
          'build_soc_coursesimsoc_uart_tx_fifo_readable',
          'build_soc_coursesimsoc_uart_tx_fifo_do_read',
          'build_soc_coursesimsoc_serial_source_data',
          'build_soc_coursesimsoc_serial_source_valid',
          'build_soc_coursesimsoc_serial_sink_ready',
          'build_soc_coursesimsoc_serial_sink_payload_data',
          'build_soc_coursesimsoc_sink_payload_data',
          'build_soc_coursesimsoc_dbus_dat_w',
          'build_soc_coursesimsoc_dbus_adr',
          'build_soc_coursesimsoc_dbus_we',
          'build_soc_coursesimsoc_dbus_cyc',
          'build_soc_coursesimsoc_dbus_stb',
          'build_soc_coursesimsoc_dbus_ack',
          'build_soc_coursesimsoc_dbus_dat_r',
          'build_soc_coursesimsoc_uart_tx_fifo_wrport_adr',
          'build_soc_coursesimsoc_uart_tx_fifo_rdport_adr',
          'build_soc_coursesimsoc_uart_tx_fifo_rdport_dat_r',
          'build_soc_coursesimsoc_uart_tx_fifo_level0',
          'build_soc_coursesimsoc_uart_tx_fifo_fifo_out_payload_data',
          ]:
    add(p)

# also any net containing 'uart_tx_fifo_wrport_dat_w'
for n, i in names.items():
    if 'uart_tx_fifo_wrport_dat_w' in n or 'uart_tx_fifo_fifo_in_payload_data' in n:
        want.append((n, i))

want = sorted(set(want))
Path('/tmp/dumpnames.txt').write_text('\n'.join(f'{i} {n}' for n, i in want))
print('ids', len(want))
for n, i in want[:12]:
    print(i, n)
