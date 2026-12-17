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
for n in ['_002129_', '_008538_', '_005810_', '_008539_', '_008542_']:
    if n in names:
        want[n] = names[n]
Path('/tmp/nandids.txt').write_text('\n'.join(f'{n} {i}' for n, i in want.items()))
print('nand nets', want)
EOF
IDS=$(awk '{print $2}' /tmp/nandids.txt | paste -sd, -)
if [ -z "$IDS" ]; then echo "no ids"; exit 0; fi
cd "$ROOT/gate" || exit 1
rm -rf out-nand && mkdir -p out-nand
GS_DUMP_FROM=140 GS_DUMP_TO=150 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-nand 2>&1 | grep -a '^DUMP' | head -4 > /tmp/gnand.txt
python3 - <<'EOF'
names = {}
for line in open('/tmp/nandids.txt'):
    n, i = line.split(); names[i] = n
for line in open('/tmp/gnand.txt'):
    t = line.split(); cyc = t[1]
    d = {names.get(i, i): v for i, v in (tok.split('=') for tok in t[2:] if '=' in tok)}
    print('cyc', cyc, d)
EOF
