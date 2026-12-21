# -*- coding: utf-8 -*-
import re
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
def load_names(p):
    d = {}
    for l in open(p):
        t = l.rstrip('\n').split(' ', 1)
        d[int(t[0])] = t[1]
    return d
def load_dump(p):
    for l in open(p):
        if l.startswith('DUMP 204 '):
            return dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', l))
    return {}
nr = load_names(ROOT + 'gate/work/program-vortex/names.txt')
np_ = load_names(ROOT + 'gate/work/program-vortex-pre/names.txt')
vr = {nr[k]: v for k, v in load_dump(ROOT + 'gate/logs/vortex-dumpall-routed.log').items() if k in nr}
vp = {np_[k]: v for k, v in load_dump(ROOT + 'gate/logs/vortex-dumpall-pre.log').items() if k in np_}
common = set(vr) & set(vp)
diff = [n for n in common if vr[n] != vp[n]]
real = [n for n in diff if not n.startswith('$gatesim$') and 'ram[' not in n and 'iq' not in n]
print('differing', len(diff), 'non-internal', len(real))
for n in real[:40]:
    print('  D %-90s r=%d p=%d' % (n[-90:], vr[n], vp[n]))
