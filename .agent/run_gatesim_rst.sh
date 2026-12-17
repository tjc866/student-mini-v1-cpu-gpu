#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
IDS="1814,1540,1541,1743,2129"
cd "$ROOT/gate" || exit 1
rm -rf out-soc20k-rst && mkdir -p out-soc20k-rst
GS_DUMP_FROM=0 GS_DUMP_TO=20 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig/program.txt" \
  "$ROOT/gate/work/program-soc-orig/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-soc20k-rst 2>&1 | grep -a '^DUMP' | head -12 > /tmp/rstdump.txt
python3 - <<'EOF'
names = {'1814':'VexRiscv.reset','1540':'dataCache_1.reset','1541':'IBusCachedPlugin_cache.reset','1743':'externalResetVector','2129':'reset_storage[1]'}
for line in open('/tmp/rstdump.txt'):
    t = line.split()
    parts = []
    for tok in t[2:]:
        if '=' in tok:
            i, v = tok.split('=')
            parts.append(f'{names.get(i,i)}={v}')
    print('cycle', t[1], ' '.join(parts))
EOF
