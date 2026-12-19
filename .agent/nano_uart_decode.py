# -*- coding: utf-8 -*-
# Decode the UART (serial_source) byte stream from the NanoChat trace O events
# -> the "token" console text that the netlist replay reproduces.
import re
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
out = []
prev_data = None
prev_valid = 0
for line in (ROOT/'gate/soc/soc_trace_nano.txt').read_text().splitlines():
    if not line.startswith('O '):
        continue
    parts = line.split()
    cyc = int(parts[1]); w = int(parts[2], 16)
    valid = (w >> 2) & 1
    data = (w >> 3) & 0xff
    # data is stable while valid=1; emit when a new byte appears (valid high and data changed)
    if valid and data != prev_data:
        out.append((cyc, data))
    if valid:
        prev_data = data
    else:
        prev_data = None
    prev_valid = valid
raw = bytes(b for _, b in out)
(ROOT/'gate/logs/nano-netlist-uart.bin').write_bytes(raw)
txt = raw.decode('utf-8', 'replace')
(ROOT/'gate/logs/nano-netlist-uart.txt').write_text(txt)
toks = re.findall(r'STUDENT_NATIVE_TOKEN step=(\d+) token=(\d+)', txt)
comp = re.findall(r'STUDENT_NATIVE_CPU_COMPLETE count=(\d+)', txt)
print('uart bytes', len(raw), 'token lines', toks, 'complete', comp)
print(txt[-400:])
