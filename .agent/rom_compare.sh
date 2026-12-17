#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
echo "=== first ROM word (sim_rom.init) ==="
head -2 sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/sim_rom.init
python3 - <<'EOF'
from pathlib import Path
names = {}
for line in open('gate/work/program-soc-orig2/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]
want = {}
for n, i in names.items():
    if 'coursesimsoc_adr' in n or 'coursesimsoc_dat_r' in n:
        want[n] = i
Path('/tmp/romids.txt').write_text('\n'.join(f'{n} {i}' for n, i in want.items()))
print('rom nets:', len(want))
EOF
IDS=$(awk '{print $2}' /tmp/romids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-rom && mkdir -p out-rom
GS_DUMP_FROM=95 GS_DUMP_TO=160 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-rom 2>&1 | grep -a '^DUMP' > /tmp/grom.txt
python3 - <<'EOF'
import re
names = {}
for line in open('/tmp/romids.txt'):
    n, i = line.split(); names[i] = n
for line in open('/tmp/grom.txt'):
    t = line.split(); cyc = int(t[1])
    if cyc not in (100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150, 155, 160): continue
    adr = 0; dat = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, v = tok.split('=')
        nm = names.get(i, '')
        if 'coursesimsoc_adr[' in nm:
            adr |= int(v) << int(nm.rsplit('[', 1)[1].rstrip(']'))
        elif 'coursesimsoc_dat_r[' in nm:
            dat |= int(v) << int(nm.rsplit('[', 1)[1].rstrip(']'))
    print('gatesim cyc', cyc, 'rom_adr=%x' % adr, 'rom_dat=%08x' % dat)
EOF
