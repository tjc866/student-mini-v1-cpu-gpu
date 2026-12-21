# -*- coding: utf-8 -*-
import re
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
def names(p):
    d = {}
    for l in open(p):
        t = l.rstrip('\n').split(' ', 1); d[t[1]] = int(t[0])
    return d
def dump(p, c):
    for l in open(p):
        if l.startswith('DUMP %s ' % c):
            return dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', l))
    return {}
nr = names(ROOT + 'gate/work/program-vortex/names.txt')
np_ = names(ROOT + 'gate/work/program-vortex-pre/names.txt')
dr = dump(ROOT + 'gate/logs/dump-routed-c1790.log', '1790')
dp = dump(ROOT + 'gate/logs/dump-pre-c1790.log', '1790')
for nm in ('mem_req_valid[0]', 'mem_req_valid[1]', 'busy', 'mem_req_addr[0]'):
    print('%-18s routed id=%s val=%s | pre id=%s val=%s' % (nm, nr.get(nm), dr.get(nr.get(nm)) if nm in nr else None,
          np_.get(nm), dp.get(np_.get(nm)) if nm in np_ else None))
print('present in routed names:', 'mem_req_valid[0]' in nr, 'pre:', 'mem_req_valid[0]' in np_)
