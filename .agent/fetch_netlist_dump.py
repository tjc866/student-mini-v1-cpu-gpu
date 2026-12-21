#!/usr/bin/env python3
# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
names = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1)
    names[t[1]] = int(t[0])
F = 'g_clusters[0].cluster.g_sockets[0].socket.g_cores[0].core.fetch.'
groups = {}
for nm, nid in names.items():
    if nm.startswith(F + 'icache_req_addr') or nm.startswith(F + 'icache_req_tag'):
        base = nm.split('[')[0] if False else nm
        groups.setdefault('addr' if 'icache_req_addr' in nm else 'tag', []).append((nm, nid))
allids = []
for k, lst in groups.items():
    lst.sort(key=lambda x: int(x[0].rsplit('[', 1)[1][:-1]) if '[' in x[0] else -1)
    print(k, len(lst), lst[0][0][-40:] if lst else '')
    allids += [x[1] for x in lst]
open(ROOT + '.agent/fetch_ids.txt', 'w').write(','.join(map(str, allids)) + '\n')
print('ids', len(allids))
