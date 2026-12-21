#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" && python3 .agent/short_trace0.py
cd "$ROOT/gate" || exit 1
mkdir -p out-dbg0; rm -f out-dbg0/*
IDS=$(cat "$ROOT/.agent/vortex_out_ids.txt")
GS_DUMP_FROM=0 GS_DUMP_TO=0 GS_DUMP_NETS="$IDS" \
  ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  "$ROOT/.agent/vortex_trace0_short.txt" out-dbg0 --check-from 3 > "$ROOT/.agent/gatesim_dump_c0_0.log" 2>&1
echo "rc=$?"
python3 - <<'PY'
import re
line = [l for l in open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/gatesim_dump_c0_0.log') if l.startswith('DUMP 0 ')][0]
pairs = re.findall(r'(\d+)=(\d)', line)
ids = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/vortex_out_ids.txt').read().strip().split(',')
vals = dict(pairs)
ones = [i for i, nid in enumerate(ids) if vals.get(nid, '0') == '1']
print('out bits =1 at cycle 0 (indices):', ones[:40], 'count', len(ones))
# expected from trace0 O0: only busy=1 (index 0)
print('expected ones: [0]')
PY
