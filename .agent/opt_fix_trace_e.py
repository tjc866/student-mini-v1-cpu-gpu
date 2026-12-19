# -*- coding: utf-8 -*-
# Clean the truncated last line of the optimized trace and append the E record.
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
src = ROOT/'gate/soc/soc_trace_opt_raw.txt'
lines = src.read_text().splitlines()
while lines and not (lines[-1].startswith('I ') or lines[-1].startswith('O ') or lines[-1].startswith('L ')):
    lines.pop()
# validate the last line is a complete event (3 fields)
while lines and lines[-1][0] in 'IO' and len(lines[-1].split()) != 3:
    lines.pop()
last = [l for l in lines if l and l[0] in 'IO'][-1]
cyc = int(last.split()[1]) + 1
out = '\n'.join(lines) + '\nE %d\n' % cyc
(ROOT/'gate/soc/soc_trace_opt.txt').write_text(out)
print('events', len(lines)-10, 'E', cyc, 'last', last)
