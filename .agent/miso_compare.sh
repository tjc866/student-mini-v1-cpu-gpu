#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'EOF'
import re
from pathlib import Path
names = {}
for line in open('gate/work/program-soc-orig2/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]
bits = {}
for n, i in names.items():
    m = re.fullmatch(r'VexRiscv\.iBusWishbone_DAT_MISO\[(\d+)\]', n)
    if m:
        bits[int(m.group(1))] = i
Path('/tmp/misoids.txt').write_text('\n'.join(f'{b} {i}' for b, i in sorted(bits.items())))
print('miso bits', len(bits), sorted(bits)[:4], sorted(bits)[-2:])
EOF
IDX=$(awk '{print $2}' /tmp/misoids.txt | paste -sd, -)
if [ -z "$IDX" ]; then echo "no DAT_MISO bits in names — try other names"; grep -E 'iBusWishbone_DAT_MISO' gate/work/program-soc-orig2/names.txt | head -6 | cut -c1-80; exit 0; fi
cd "$ROOT/gate" || exit 1
rm -rf out-miso && mkdir -p out-miso
GS_DUMP_FROM=130 GS_DUMP_TO=200 GS_DUMP_NETS="$IDX" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-miso 2>&1 | grep -a '^DUMP' > /tmp/gmiso.txt
python3 - <<'EOF'
bits = {}
for line in open('/tmp/misoids.txt'):
    b, i = line.split(); bits[i] = int(b)
for line in open('/tmp/gmiso.txt'):
    t = line.split(); cyc = int(t[1])
    if cyc not in (130, 140, 145, 150, 152, 155, 160, 170, 180, 200): continue
    v = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, x = tok.split('=')
        if i in bits and x == '1': v |= (1 << bits[i])
    print('gatesim cyc', cyc, 'DAT_MISO=%08x' % v)
EOF
