# -*- coding: utf-8 -*-
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/build/tests/regression/nano/vortex_icache_trace.txt'
prev = None
for l in open(p):
    t = l.split()
    if len(t) != 8:
        continue
    cyc = int(t[0]); tm = int(t[1]); lp = int(t[2]); tr = t[3]; dr = t[4]
    rd = int(t[5]); wr = int(t[6]); ad = t[7]
    key = (tm, lp, tr, dr, rd, wr, ad)
    if key != prev:
        print('%5d tm=%d lp=%d tagr=%s datar=%s rd=%d wr=%d addr=%s' % (cyc, tm, lp, tr, dr, rd, wr, ad))
        prev = key
