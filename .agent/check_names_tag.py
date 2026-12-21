# -*- coding: utf-8 -*-
lines = open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/work/program-vortex/names.txt').read().splitlines()
print('total names', len(lines))
hits = [l for l in lines if 'mem_req_tag' in l]
print('tag names', len(hits))
for l in hits:
    print(l)
print('last 5:', lines[-5:])
