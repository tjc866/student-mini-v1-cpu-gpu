# -*- coding: utf-8 -*-
import re, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
def load_names(p):
    d = {}
    for l in open(p):
        t = l.rstrip('\n').split(' ', 1)
        d[int(t[0])] = t[1]
    return d
def load_dumps(p):
    res = {}
    for l in open(p):
        if l.startswith('DUMP '):
            t = l.split(' ', 2)
            cyc = int(t[1])
            res[cyc] = dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', t[2]))
    return res
nr = load_names(ROOT + 'gate/work/program-vortex/names.txt')
np_ = load_names(ROOT + 'gate/work/program-vortex-pre/names.txt')
dr = load_dumps(ROOT + 'gate/logs/vortex-dumpall-routed.log')
dp = load_dumps(ROOT + 'gate/logs/vortex-dumpall-pre.log')
print('cycles routed', sorted(dr), 'pre', sorted(dp))
for cyc in sorted(set(dr) & set(dp)):
    vr = {nr[k]: v for k, v in dr[cyc].items() if k in nr}
    vp = {np_[k]: v for k, v in dp[cyc].items() if k in np_}
    common = set(vr) & set(vp)
    diff = [n for n in common if vr[n] != vp[n]]
    real = [n for n in diff if not n.startswith('$gatesim$') and 'ram[' not in n and 'iq' not in n]
    print('cycle', cyc, 'common', len(common), 'differing', len(diff), 'real', len(real))
    for n in real[:12]:
        print('   D %-90s r=%d p=%d' % (n[-90:], vr[n], vp[n]))
