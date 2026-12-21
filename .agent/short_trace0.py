# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
src = open(ROOT + 'gate/logs/vortex-nano-trace0.txt')
out = open(ROOT + '.agent/vortex_trace0_short.txt', 'w')
for l in src:
    if l.startswith('L'):
        out.write(l); continue
    if l.startswith('E'):
        break
    t = l.split()
    if int(t[1]) > 2:
        break
    out.write(l)
out.write('E 3\n')
out.close()
print('ok')
