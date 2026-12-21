#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate || exit 1
python3 - <<'PY'
import subprocess, os
from pathlib import Path
ports = {}
for l in Path('unit-program-gpu-pipe-routed/program.txt').read_text().splitlines():
    if l.startswith('PORT '):
        p = l.split()
        ports[p[1]] = [int(x) for x in p[3:]]
name = {}
for k, v in ports.items():
    for i, n in enumerate(v): name[n] = (k, i)
nets = ','.join(str(n) for v in ports.values() for n in v)
env = dict(os.environ); env['GS_DUMP_FROM'] = '20'; env['GS_DUMP_TO'] = '34'; env['GS_DUMP_NETS'] = nets
os.makedirs('out-gpu-dbg', exist_ok=True)
r = subprocess.run(['./work/gatesim', 'unit-program-gpu-pipe-routed/program.txt',
    'unit-program-gpu-pipe-routed/saifmap.txt', 'unit-tb-gpu/unit_pipe.trace', 'out-gpu-dbg'],
    capture_output=True, text=True, env=env, timeout=600)
for line in (r.stderr+r.stdout).splitlines():
    if not line.startswith('DUMP'): continue
    p = line.split()
    vals = dict(pp.split('=') for pp in p[2:])
    groups = {}
    for k, v in vals.items():
        nm = name.get(int(k))
        if not nm: continue
        g, b = nm
        groups.setdefault(g, {})[b] = int(v)
    row = {g: sum(v << b for b, v in d.items()) for g, d in groups.items()}
    print(p[1], ' '.join(f'{g}=0x{v:x}' for g, v in sorted(row.items())))
PY
