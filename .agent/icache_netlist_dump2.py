#!/usr/bin/env python3
# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
names = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1)
    names[t[1]] = int(t[0])
B = 'g_clusters[0].cluster.g_sockets[0].socket.icache.g_cache_wrap[0].cache_wrap.g_cache.cache.g_banks[0].bank.'
specs = [('read', B + 'cache_data.g_data_slice[0].data_store.read', 1),
         ('rdata', B + 'cache_data.g_data_slice[0].data_store.rdata', 32),
         ('write', B + 'cache_data.fill', 1),
         ('addr', B + 'cache_data.data_addr', 8),
         ('tagrdata', B + 'cache_tags.tag_rdata', 80)]
ids = {}
allids = []
for key, base, w in specs:
    bn = [base + '[%d]' % i for i in range(w)] if w > 1 else [base]
    miss = [b for b in bn if b not in names]
    print(key, 'missing', len(miss), (miss[:1] if miss else ''))
    ids[key] = [names[b] for b in bn if b in names]
    allids += ids[key]
open(ROOT + '.agent/icache_ids2.txt', 'w').write(','.join(map(str, allids)) + '\n')
print('ids', len(allids))
