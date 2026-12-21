# -*- coding: utf-8 -*-
# Build the list of out-net ids (MSB-first, same order as the trace) for GS_DUMP_NETS, and a short trace.
import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
nl = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')
O = ['busy', 'mem_req_valid', 'mem_req_rw', 'mem_req_byteen', 'mem_req_addr', 'mem_req_data', 'mem_req_tag',
     'mem_rsp_ready', 'dcr_rsp_valid', 'dcr_rsp_data']
ids = {}
for i, l in enumerate(open(ROOT + 'gate/work/program-vortex/names.txt')):
    t = l.rstrip('\n').split(' ', 1)
    ids[t[1]] = int(t[0])
out_ids = []
for p in O:
    kind, bits = nl.ports[p]
    for b in reversed(bits):
        out_ids.append(ids[b])
print('out ids', len(out_ids))
open(ROOT + '.agent/vortex_out_ids.txt', 'w').write(','.join(map(str, out_ids)) + '\n')
# short trace: header + events up to cycle 2 + E 3
src = open(ROOT + 'gate/logs/vortex-nano-trace.txt')
out = open(ROOT + '.agent/vortex_trace_short.txt', 'w')
n = 0
for l in src:
    if l.startswith('L'):
        out.write(l); continue
    if l.startswith('E'):
        break
    t = l.split()
    if int(t[1]) > 2:
        break
    out.write(l); n += 1
out.write('E 3\n')
out.close()
print('short events', n)
