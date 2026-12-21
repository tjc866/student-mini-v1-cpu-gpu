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
dr = load_dump(ROOT + 'gate/logs/vortex-dumpall-routed.log')
dp = load_dump(ROOT + 'gate/logs/vortex-dumpall-pre.log')
print('dumped routed', len(dr), 'pre', len(dp))
vr = {nr[k]: v for k, v in dr.items() if k in nr}
vp = {np_[k]: v for k, v in dp.items() if k in np_}
common = set(vr) & set(vp)
diff = [n for n in common if vr[n] != vp[n]]
print('common', len(common), 'differing', len(diff))
# only-in-one
onlyr = set(vr) - set(vp)
onlyp = set(vp) - set(vr)
print('only routed', len(onlyr), 'only pre', len(onlyp))
for n in diff[:20]:
    print('  D', n[-90:], 'routed', vr[n], 'pre', vp[n])
