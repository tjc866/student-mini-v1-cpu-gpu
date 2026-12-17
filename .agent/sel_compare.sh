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
    if 'builder_slave_sel_r' in n or n == 'builder_shared_adr' or n.startswith('builder_shared_adr['):
        want[n] = i
Path('/tmp/selids.txt').write_text('\n'.join(f'{n} {i}' for n, i in want.items()))
print('sel nets', len(want))
EOF
IDS=$(awk '{print $2}' /tmp/selids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-sel && mkdir -p out-sel
GS_DUMP_FROM=140 GS_DUMP_TO=160 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-sel 2>&1 | grep -a '^DUMP' | head -6 > /tmp/gsel.txt
python3 - <<'EOF'
names = {}
for line in open('/tmp/selids.txt'):
    n, i = line.split(); names[i] = n
for line in open('/tmp/gsel.txt'):
    t = line.split()
    cyc = t[1]
    sel = 0; adr = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, v = tok.split('=')
        nm = names.get(i, '')
        if 'slave_sel_r[' in nm:
            sel |= int(v) << int(nm.rsplit('[', 1)[1].rstrip(']'))
        elif 'shared_adr[' in nm:
            adr |= int(v) << int(nm.rsplit('[', 1)[1].rstrip(']'))
    print('cyc', cyc, 'slave_sel_r=%02x' % sel, 'shared_adr=%08x' % adr)
EOF
