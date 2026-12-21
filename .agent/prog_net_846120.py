# -*- coding: utf-8 -*-
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
prog = open(ROOT + 'gate/work/program-vortex/program.txt').read().splitlines()
names = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1)
    names[int(t[0])] = t[1]
target = '846120'
hits = [l for l in prog if (' ' + target + ' ') in ' ' + l + ' ']
print('lines referencing', target, ':', len(hits))
for h in hits[:8]:
    print(h[:200])
print('net name:', names.get(846120))
# ports section
for l in prog:
    if l.startswith('PORT mem_req_tag'):
        print('PORT line:', l[:160])
