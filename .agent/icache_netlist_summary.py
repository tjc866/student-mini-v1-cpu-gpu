# -*- coding: utf-8 -*-
import re
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
names = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1); names[int(t[0])] = t[1]
names_inv = {v: k for k, v in names.items()}
B = 'g_clusters[0].cluster.g_sockets[0].socket.icache.g_cache_wrap[0].cache_wrap.g_cache.cache.g_banks[0].bank.'
fields = {'read': (B+'cache_data.g_data_slice[0].data_store.read', 1),
          'rdata': (B+'cache_data.g_data_slice[0].data_store.rdata', 32),
          'write': (B+'cache_data.fill', 1),
          'addr': (B+'cache_data.data_addr', 8),
          'tagrdata': (B+'cache_tags.tag_rdata', 80)}
id2 = {}
for k, (base, w) in fields.items():
    for i in range(w):
        nm = base + ('' if w == 1 else '[%d]' % i)
        id2[names_inv[nm]] = (k, i)
prev = None
for l in open(ROOT + 'gate/logs/vortex-icache-netlist.log'):
    if not l.startswith('DUMP '):
        continue
    t = l.split(' ', 2); cyc = int(t[1])
    pairs = dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', t[2]))
    v = {k: 0 for k in fields}
    for nid, (k, i) in id2.items():
        if pairs.get(nid):
            v[k] |= (1 << i)
    key = tuple(v[k] for k in ('read', 'write', 'addr', 'tagrdata', 'rdata'))
    if key != prev:
        print('%5d read=%d write=%d addr=%x tagrdata=%x rdata=%x' % (cyc, v['read'], v['write'], v['addr'], v['tagrdata'], v['rdata']))
        prev = key
