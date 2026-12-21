# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
nl = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
I = ['reset', 'mem_req_ready', 'mem_rsp_valid', 'mem_rsp_data', 'mem_rsp_tag', 'dcr_req_valid', 'dcr_req_rw',
     'dcr_req_addr', 'dcr_req_data', 'start']
W = {n: len(nl.ports[n][1]) for n in I}
tot = sum(W.values())
def decode(vals):
    v = int(vals, 16); off = tot; out = {}
    for n in I:
        off -= W[n]; out[n] = (v >> off) & ((1 << W[n]) - 1)
    return out
for l in open(ROOT + 'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L') or l.startswith('E') or not l.strip():
        continue
    t = l.split()
    if int(t[1]) > 130:
        break
    if t[0] != 'I':
        continue
    d = decode(t[2])
    print('I %4s rst=%d mreq_rdy=%x mrsp_v=%x dcr_v=%d dcr_rw=%d dcr_a=%x dcr_d=%x start=%d' % (
        t[1], d['reset'], d['mem_req_ready'], d['mem_rsp_valid'], d['dcr_req_valid'], d['dcr_req_rw'],
        d['dcr_req_addr'], d['dcr_req_data'], d['start']))
