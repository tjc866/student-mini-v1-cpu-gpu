# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
nl = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
O = ['busy', 'mem_req_valid', 'mem_req_rw', 'mem_req_byteen', 'mem_req_addr', 'mem_req_data', 'mem_req_tag', 'mem_rsp_ready', 'dcr_rsp_valid', 'dcr_rsp_data']
I = ['reset', 'mem_req_ready', 'mem_rsp_valid', 'mem_rsp_data', 'mem_rsp_tag', 'dcr_req_valid', 'dcr_req_rw', 'dcr_req_addr', 'dcr_req_data', 'start']
WO = {n: len(nl.ports[n][1]) for n in O}
WI = {n: len(nl.ports[n][1]) for n in I}
def dec(vals, W, names):
    v = int(vals, 16); off = sum(W[n] for n in names); out = {}
    for n in names:
        off -= W[n]; out[n] = (v >> off) & ((1 << W[n]) - 1)
    return out
lo, hi = int(sys.argv[1]), int(sys.argv[2])
ci = co = None
for l in open(ROOT + 'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L') or l.startswith('E') or not l.strip():
        continue
    t = l.split(); k = int(t[1])
    if k > hi:
        break
    if t[0] == 'I':
        ci = t[2]
    else:
        co = t[2]
    if k >= lo:
        dI = dec(ci, WI, I); dO = dec(co, WO, O)
        print('cyc %d  I: rst=%d mq_rdy=%d mrsp_v=%d mrsp_tag=%x dcr_v=%d rw=%d addr=%x data=%x start=%d' % (
            k, dI['reset'], dI['mem_req_ready'], dI['mem_rsp_valid'], dI['mem_rsp_tag'], dI['dcr_req_valid'],
            dI['dcr_req_rw'], dI['dcr_req_addr'], dI['dcr_req_data'], dI['start']))
        print('        O: busy=%d req_v=%d rw=%d addr=%x tag=%x rsp_rdy=%d dcr_rsp_v=%d' % (
            dO['busy'], dO['mem_req_valid'], dO['mem_req_rw'], dO['mem_req_addr'], dO['mem_req_tag'],
            dO['mem_rsp_ready'], dO['dcr_rsp_valid']))
