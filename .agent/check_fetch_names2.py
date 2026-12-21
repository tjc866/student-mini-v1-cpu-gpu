# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
for f in ('gate/work/program-vortex/names.txt', 'gate/work/program-vortex-pre/names.txt'):
    found = set()
    for l in open(ROOT + f):
        nm = l.rstrip('\n').split(' ', 1)[1]
        if 'core.fetch.icache_req' in nm:
            found.add(nm.rsplit('[', 1)[0])
    print(f, len(found))
    for b in sorted(found)[:12]:
        print('   ', b[-90:])
