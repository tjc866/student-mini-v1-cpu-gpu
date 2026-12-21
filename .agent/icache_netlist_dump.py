#!/usr/bin/env python3
# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
names = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1)
    names[t[1]] = int(t[0])
P = 'g_clusters[0].cluster.g_sockets[0].socket.icache.g_cache_wrap[0].cache_wrap.g_cache.cache.g_banks[0].bank.cache_data.g_data_slice[0].data_store.'
T = 'g_clusters[0].cluster.g_sockets[0].socket.icache.g_cache_wrap[0].cache_wrap.g_cache.cache.g_banks[0].bank.cache_tags.tag_store.'
ids = {}
for key, base, w in (('read', P + 'read', 1), ('write', P + 'write', 1), ('addr', P + 'addr', 8),
                     ('wdata', P + 'wdata', 32), ('rdata', P + 'rdata', 32),
                     ('tread', T + 'read', 1), ('twrite', T + 'write', 1),
                     ('traddr', T + 'raddr', 6), ('twaddr', T + 'waddr', 6), ('twren', T + 'wren', 4),
                     ('tdata', T + 'wdata', 80), ('trdata', T + 'rdata', 80)):
    bitnames = [base + '[%d]' % i for i in range(w)] if w > 1 else [base]
    miss = [b for b in bitnames if b not in names]
    if miss:
        print('MISSING', key, len(miss), miss[:2])
    ids[key] = [names[b] for b in bitnames if b in names]
allids = []
for k, v in ids.items():
    allids += v
open(ROOT + '.agent/icache_ids.txt', 'w').write(','.join(map(str, allids)) + '\n')
print('ids', len(allids))
# trace cut to 1800
out = open(ROOT + '.agent/vortex_trace0_1800.txt', 'w')
for l in open(ROOT + 'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L'):
        out.write(l); continue
    if l.startswith('E'):
        break
    t = l.split()
    if int(t[1]) > 1800:
        break
    out.write(l)
out.write('E 1801\n'); out.close()
print('trace ok')
