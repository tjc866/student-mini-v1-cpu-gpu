# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
nl = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
O = ['busy', 'mem_req_valid', 'mem_req_rw', 'mem_req_byteen', 'mem_req_addr', 'mem_req_data', 'mem_req_tag',
     'mem_rsp_ready', 'dcr_rsp_valid', 'dcr_rsp_data']
I = ['reset', 'mem_req_ready', 'mem_rsp_valid', 'mem_rsp_data', 'mem_rsp_tag', 'dcr_req_valid', 'dcr_req_rw',
     'dcr_req_addr', 'dcr_req_data', 'start']
W = {n: len(nl.ports[n][1]) for n in O + I}
def decode(vals, total, names):
    v = int(vals, 16)
    off = total
    out = {}
    for n in names:
        w = W[n]
        off -= w
        out[n] = (v >> off) & ((1 << w) - 1)
    return out
CYC = int(sys.argv[1]) if len(sys.argv) > 1 else 199
curI = curO = None
Icyc = Ocyc = None
last = None
for l in open(ROOT + 'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L') or l.startswith('E') or not l.strip():
        continue
    t = l.split()
    k = int(t[1])
    if k > CYC:
        break
    last = (t[0], k)
    if t[0] == 'I':
        curI = t[2]
    else:
        curO = t[2]
print('last event <=', CYC, last)
dI = decode(curI, sum(W[n] for n in I), I)
dO = decode(curO, sum(W[n] for n in O), O)
for n in I:
    print('I %-16s %x' % (n, dI[n]))
for n in O:
    print('O %-16s %x' % (n, dO[n]))
