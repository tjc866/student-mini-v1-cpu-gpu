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
    m = re.search(r'fetchPc_pcReg\s+\[(\d+)\]$', n)
    if m:
        bits[int(m.group(1))] = i
Path('/tmp/pcids.txt').write_text('\n'.join(f'{b} {i}' for b, i in sorted(bits.items())))
print('pc bits', len(bits))
EOF
IDX=$(awk '{print $2}' /tmp/pcids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-pc4 && mkdir -p out-pc4
GS_DUMP_FROM=0 GS_DUMP_TO=4300 GS_DUMP_NETS="$IDX" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-pc4 2>&1 | grep -a '^DUMP' > /tmp/gpc.txt
wc -l /tmp/gpc.txt
python3 - <<'EOF'
bits = {}
for line in open('/tmp/pcids.txt'):
    b, i = line.split(); bits[i] = int(b)
rows = {}
for line in open('/tmp/gpc.txt'):
    t = line.split()
    cyc = int(t[1]); pc = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, v = tok.split('=')
        if i in bits and v == '1': pc |= (1 << bits[i])
    rows[cyc] = pc
rtl = {}
for line in open('/tmp/rtlpc.txt'):
    t = line.split()
    if len(t) > 2 and t[1].isdigit():
        c = int(t[1])
        if c == 0 or c % 100 == 0 or 4158 <= c <= 4166:
            m = t[2]
            if m.startswith('pc='):
                rtl[c] = int(m[3:], 16)
first = None
for c in sorted(rtl):
    if c in rows and rows[c] != rtl[c]:
        first = c; print('first divergence at', c, 'rtl', hex(rtl[c]), 'gatesim', hex(rows[c])); break
if first is None:
    print('no divergence; samples:', [(c, hex(rtl[c]), hex(rows.get(c, -1))) for c in sorted(rtl)[:8]])
else:
    for c in sorted(rtl):
        if c <= first + 200: print(c, hex(rtl[c]), hex(rows.get(c, -1)))
EOF
