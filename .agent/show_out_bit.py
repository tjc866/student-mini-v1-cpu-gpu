# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
nl = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
O = ['busy', 'mem_req_valid', 'mem_req_rw', 'mem_req_byteen', 'mem_req_addr', 'mem_req_data', 'mem_req_tag',
     'mem_rsp_ready', 'dcr_rsp_valid', 'dcr_rsp_data']
ids = {}
for l in open(ROOT + 'gate/work/program-vortex/names.txt'):
    t = l.rstrip('\n').split(' ', 1)
    ids[t[1]] = int(t[0])
out_names = []
for p in O:
    kind, bits = nl.ports[p]
    for b in reversed(bits):
        out_names.append(b)
for i in range(1215, 1226):
    print(i, out_names[i])
print('ids 1220 ->', ids[out_names[1220]])
# where is this net connected in the routed netlist (who drives)?
name = out_names[1220]
print('net name', name)
