# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
lines = [l.rstrip('\n').split(' ', 1) for l in open(ROOT + 'gate/work/program-vortex/names.txt')]
seen = set()
for _, nm in lines:
    if 'fetch' in nm and 'icache' in nm:
        base = nm.rsplit('[', 1)[0]
        if base not in seen:
            seen.add(base)
print('fetch+icache bases', len(seen))
for b in list(seen)[:25]:
    print('  ', b[-110:])
seen2 = set()
for _, nm in lines:
    if '.fetch.' in nm or 'fetch.' in nm:
        base = nm.rsplit('[', 1)[0]
        if base not in seen2:
            seen2.add(base)
print('fetch bases', len(seen2))
for b in list(seen2)[:25]:
    print('  ', b[-110:])
