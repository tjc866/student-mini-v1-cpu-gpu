# -*- coding: utf-8 -*-
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/build/tests/regression/nano/vortex_icache_trace.txt'
prev = None
for l in open(p):
    t = l.split()
    if len(t) < 10:
        continue
    cyc = int(t[0]); a = int(t[8], 16); g = int(t[9], 16)
    if (a, g) != prev:
        print('%5d req_addr=%x req_tag=%x' % (cyc, a, g))
        prev = (a, g)
