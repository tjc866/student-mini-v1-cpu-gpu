#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'EOF'
from pathlib import Path
import re
names = {}
for line in open('gate/work/program-soc-orig2/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]
want = {}
for n, i in names.items():
    if n.endswith('IBusCachedPlugin_fetchPc_booted') or n.endswith('IBusCachedPlugin_fetchPc_output_ready') \
       or n.endswith('IBusCachedPlugin_fetchPc_output_valid') or n.endswith('IBusCachedPlugin_fetchPc_inc') \
       or n.endswith('VexRiscv.reset') or n.endswith('IBusCachedPlugin_iBusRsp_stages_0_output_ready') \
       or n.endswith('IBusCachedPlugin_iBusRsp_stages_0_output_valid') \
       or n.endswith('IBusCachedPlugin_iBusRsp_stages_1_input_ready'):
        want[n] = i
for n, i in sorted(want.items()):
    print(i, n)
Path('/tmp/bootids.txt').write_text('\n'.join(f'{n} {i}' for n, i in want.items()))
EOF
IDS=$(awk '{print $2}' /tmp/bootids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-boot && mkdir -p out-boot
GS_DUMP_FROM=0 GS_DUMP_TO=8 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-boot 2>&1 | grep -a '^DUMP' | head -10 > /tmp/bootdump.txt
python3 - <<'EOF'
names = {}
for line in open('/tmp/bootids.txt'):
    n, i = line.split()
    names[i] = n
for line in open('/tmp/bootdump.txt'):
    t = line.split()
    out = [f'{names.get(i,i)}={v}' for i, v in (tok.split('=') for tok in t[2:] if '=' in tok)]
    print('cyc', t[1], ' '.join(out))
EOF
