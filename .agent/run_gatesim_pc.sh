#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'EOF'
import re
from pathlib import Path
names = {}
for line in open('gate/work/program-soc-orig/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]
ids = []
bits = {}
for n, i in names.items():
    m = re.search(r'fetchPc_pcReg\s+\[(\d+)\]$', n)
    if m:
        bits[int(m.group(1))] = i
print('pc bits', len(bits), sorted(bits)[:5], sorted(bits)[-3:])
Path('/tmp/pcids.txt').write_text('\n'.join(f'{b} {i}' for b, i in sorted(bits.items())))
EOF
IDX=$(awk '{print $2}' /tmp/pcids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-soc20k-pc && mkdir -p out-soc20k-pc
GS_DUMP_FROM=4157 GS_DUMP_TO=4163 GS_DUMP_NETS="$IDX" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig/program.txt" \
  "$ROOT/gate/work/program-soc-orig/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-soc20k-pc 2>&1 | grep -a '^DUMP' | head -8 > /tmp/pcdump.txt
python3 - <<'EOF'
bits = {}
for line in open('/tmp/pcids.txt'):
    b, i = line.split()
    bits[i] = int(b)
for line in open('/tmp/pcdump.txt'):
    t = line.split()
    cyc = t[1]
    pc = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, v = tok.split('=')
        if i in bits and v == '1':
            pc |= (1 << bits[i])
    print('gatesim cycle', cyc, 'pc =', hex(pc))
EOF
