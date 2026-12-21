#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate || exit 1
python3 - <<'PY'
import re, subprocess, os
from pathlib import Path
sm = Path('unit-program-gpu-pipe-routed/saifmap.txt').read_text().splitlines()
want = {}
for l in sm:
    m = re.match(r'^T (out_\w+)\[(\d+)\] (\d+)', l)
    if m: want[m.group(1)] = want.get(m.group(1), [])+( [(int(m.group(2)), int(m.group(3)))] )
sigs = {}
for k, v in want.items():
    v.sort()
    sigs[k] = [n for _, n in v]
print({k: len(v) for k, v in sigs.items()})
nets = ','.join(str(n) for v in sigs.values() for n in v)
name = {}
for k, v in sigs.items():
    for i, n in enumerate(v): name[n] = (k, i)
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
