#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'EOF'
from pathlib import Path
names = {}
for line in open('gate/work/program-soc-orig2/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]
want = {}
for n, i in names.items():
    if 'coursesimsoc_ram_bus_dat_r' in n or 'builder_done' in n or n == 'rom_dat0' or n.startswith('rom_dat0['):
        want[n] = i
Path('/tmp/ramid.txt').write_text('\n'.join(f'{n} {i}' for n, i in want.items()))
print('rom/shared nets', len(want), sorted(want)[:4])
EOF
IDS=$(awk '{print $2}' /tmp/ramid.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-ram && mkdir -p out-ram
GS_DUMP_FROM=140 GS_DUMP_TO=145 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-ram 2>&1 | grep -a '^DUMP' | head -4 > /tmp/gram.txt
python3 - <<'EOF'
names = {}
for line in open('/tmp/ramid.txt'):
    n, i = line.split(); names[i] = n
for line in open('/tmp/gram.txt'):
    t = line.split(); cyc = t[1]
    bus = 0; done = None; rom = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, v = tok.split('=')
        nm = names.get(i, '')
        if 'coursesimsoc_ram_bus_dat_r[' in nm:
            bus |= int(v) << int(nm.rsplit('[', 1)[1].rstrip(']'))
        elif 'rom_dat0[' in nm:
            rom |= int(v) << int(nm.rsplit('[', 1)[1].rstrip(']'))
        elif 'builder_done' in nm:
            done = v
    print('cyc', cyc, 'rom_dat0=%08x' % rom, 'ram_bus_dat_r=%08x' % bus, 'builder_done=', done)
EOF
