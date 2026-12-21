#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-fetch; rm -f out-fetch/*
IDS=$(cat "$ROOT/.agent/fetch_ids.txt")
GS_DUMP_FROM=1700 GS_DUMP_TO=1800 GS_DUMP_NETS="$IDS" \
  ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  "$ROOT/.agent/vortex_trace0_1800.txt" out-fetch --check-from 1000000 \
  > "$ROOT/gate/logs/vortex-fetch-netlist.log" 2>&1
echo "rc=$?"
python3 - <<'PY'
import re
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
names = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1); names[t[1]] = int(t[0])
F = 'g_clusters[0].cluster.g_sockets[0].socket.g_cores[0].core.fetch.'
ids = {}
for kind in ('icache_req_addr', 'icache_req_tag'):
    for i in range(40):
        for nm in (F + '%s[%d]' % (kind, i),):
            if nm in names:
                ids[names[nm]] = (kind, i)
prev = None
for l in open(ROOT + 'gate/logs/vortex-fetch-netlist.log'):
    if not l.startswith('DUMP '):
        continue
    t = l.split(' ', 2); cyc = int(t[1])
    pairs = dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', t[2]))
    v = {'icache_req_addr': 0, 'icache_req_tag': 0}
    for nid, (kind, i) in ids.items():
        if pairs.get(nid):
            v[kind] |= (1 << i)
    key = (v['icache_req_addr'], v['icache_req_tag'])
    if key != prev:
        print('%5d req_addr=%x req_tag=%x' % (cyc, v['icache_req_addr'], v['icache_req_tag']))
        prev = key
PY
