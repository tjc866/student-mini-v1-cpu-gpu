#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
GW=$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
cd "$ROOT" || exit 1
python3 .agent/patch_feq_miso.py
cd "$GW" || exit 1
timeout -k 10 900 make -C obj_dir -f Vsim.mk Vsim > /tmp/feq_relink8.log 2>&1
echo "relink_rc=$?"
grep -iE ' error' /tmp/feq_relink8.log | head -3
timeout -k 5 15 ./obj_dir/Vsim < /dev/null 2>&1 | grep -a 'RTLDBG' | awk '$2>=140 && $2<=200' > /tmp/rtlmiso.txt
head -4 /tmp/rtlmiso.txt | cut -c1-180
echo "=== gatesim regNext bits ==="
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
    m = re.fullmatch(r'VexRiscv\.iBusWishbone_DAT_MISO_regNext\[(\d+)\]', n)
    if m:
        bits[int(m.group(1))] = i
Path('/tmp/misoids.txt').write_text('\n'.join(f'{b} {i}' for b, i in sorted(bits.items())))
print('miso regNext bits', len(bits))
EOF
IDX=$(awk '{print $2}' /tmp/misoids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-miso && mkdir -p out-miso
GS_DUMP_FROM=140 GS_DUMP_TO=200 GS_DUMP_NETS="$IDX" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-miso 2>&1 | grep -a '^DUMP' > /tmp/gmiso.txt
python3 - <<'EOF'
bits = {}
for line in open('/tmp/misoids.txt'):
    b, i = line.split(); bits[i] = int(b)
for line in open('/tmp/gmiso.txt'):
    t = line.split(); cyc = int(t[1])
    if cyc not in (140, 145, 150, 152, 155, 160, 170, 180, 200): continue
    v = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, x = tok.split('=')
        if i in bits and x == '1': v |= (1 << bits[i])
    print('gatesim cyc', cyc, 'miso_regNext=%08x' % v)
EOF
