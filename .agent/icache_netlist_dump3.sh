#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-ic; rm -f out-ic/*
IDS=$(cat "$ROOT/.agent/icache_ids2.txt")
GS_DUMP_FROM=1700 GS_DUMP_TO=1810 GS_DUMP_NETS="$IDS" \
  ./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  "$ROOT/.agent/vortex_trace0_1800.txt" out-ic --check-from 1000000 \
  > "$ROOT/gate/logs/vortex-icache-netlist.log" 2>&1
echo "rc=$?"
python3 - <<'PY'
import re
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
names = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1); names[int(t[0])] = t[1]
B = 'g_clusters[0].cluster.g_sockets[0].socket.icache.g_cache_wrap[0].cache_wrap.g_cache.cache.g_banks[0].bank.'
nid = {}
for l in open(ROOT + '.agent/icache_ids2.txt'):
    pass
# rebuild id map from names
def ids_of(base, w):
    return [names_inv[base + '[%d]' % i] if w > 1 else names_inv[base] for i in range(max(w,1))]
names_inv = {v: k for k, v in names.items()}
fields = {'read': (B+'cache_data.g_data_slice[0].data_store.read', 1),
          'rdata': (B+'cache_data.g_data_slice[0].data_store.rdata', 32),
          'write': (B+'cache_data.fill', 1),
          'addr': (B+'cache_data.data_addr', 8),
          'tagrdata': (B+'cache_tags.tag_rdata', 80)}
id2 = {}
for k, (base, w) in fields.items():
    for i in range(w):
        nm = base + ('' if w == 1 else '[%d]' % i)
        id2[names_inv[nm]] = (k, i, w)
for l in open(ROOT + 'gate/logs/vortex-icache-netlist.log'):
    if not l.startswith('DUMP '):
        continue
    t = l.split(' ', 2); cyc = int(t[1])
    pairs = dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', t[2]))
    vals = {k: 0 for k in fields}
    for nid2, (k, i, w) in id2.items():
        if pairs.get(nid2):
            vals[k] |= (1 << i)
    print('%5d read=%d write=%d addr=%x tagrdata=%x rdata=%x' % (cyc, vals['read'], vals['write'], vals['addr'], vals['tagrdata'], vals['rdata']))
PY
