# -*- coding: utf-8 -*-
import re, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
cycles = sys.argv[1:] or ['111', '112', '113', '114']
def names(p):
    d = {}
    for l in open(p):
        t = l.rstrip('\n').split(' ', 1); d[int(t[0])] = t[1]
    return d
def dump(p, c):
    for l in open(p):
        if l.startswith('DUMP %s ' % c):
            return dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', l))
    return {}
nr = names(ROOT + 'gate/work/program-vortex/names.txt')
np_ = names(ROOT + 'gate/work/program-vortex-pre/names.txt')
for c in cycles:
    dr = dump(ROOT + 'gate/logs/dump-routed-c%s.log' % c, c)
    dp = dump(ROOT + 'gate/logs/dump-pre-c%s.log' % c, c)
    vr = {nr[k]: v for k, v in dr.items() if k in nr}
    vp = {np_[k]: v for k, v in dp.items() if k in np_}
    common = set(vr) & set(vp)
    diff = [n for n in common if vr[n] != vp[n]]
    real = [n for n in diff if not n.startswith('$gatesim$') and 'ram[' not in n and 'iq' not in n]
    print('cycle %s common %d diff %d real %d' % (c, len(common), len(diff), len(real)))
    for n in real[:10]:
        print('    D %-85s r=%d p=%d' % (n[-85:], vr[n], vp[n]))
