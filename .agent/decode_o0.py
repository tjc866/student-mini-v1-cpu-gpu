# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
nl = g.parse_netlist(Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
O = ['busy', 'mem_req_valid', 'mem_req_rw', 'mem_req_byteen', 'mem_req_addr', 'mem_req_data', 'mem_req_tag',
     'mem_rsp_ready', 'dcr_rsp_valid', 'dcr_rsp_data']
I = ['reset', 'mem_req_ready', 'mem_rsp_valid', 'mem_rsp_data', 'mem_rsp_tag', 'dcr_req_valid', 'dcr_req_rw',
     'dcr_req_addr', 'dcr_req_data', 'start']
def widths(names):
    return [(n, len(nl.ports[n][1])) for n in names]
print('I layout', widths(I), 'total', sum(w for _, w in widths(I)))
print('O layout', widths(O), 'total', sum(w for _, w in widths(O)))
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/vortex-nano-trace0.txt'
ev = {}
for l in open(p):
    if l.startswith('L') or l.startswith('E') or not l.strip():
        continue
    t = l.split()
    if t[0] == 'O' and t[1] == '0':
        ev['O0'] = t[2]
    if t[0] == 'I' and t[1] == '0':
        ev['I0'] = t[2]
for key, names in (('I0', I), ('O0', O)):
    v = int(ev[key], 16)
    tot = sum(w for _, w in widths(names))
    print(key, 'hexlen', len(ev[key]), 'bits', tot)
    off = tot
    for n, w in widths(names):
        off -= w
        print('   %-16s %s' % (n, format((v >> off) & ((1 << w) - 1), 'x')))
