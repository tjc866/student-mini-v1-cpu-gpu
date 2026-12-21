# -*- coding: utf-8 -*-
# Build the gatesim --qualify file for the Vortex netlist: mem_req_* fields are only
# compared when that port's mem_req_valid is 1 (RTL value), dcr_rsp_data when dcr_rsp_valid is 1.
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
# out vector layout (MSB-first):
# 0 busy | 1-2 mem_req_valid[1..0] | 3-4 mem_req_rw | 5-132 byteen(2x64) | 133-184 addr(2x26)
# 185-1208 data(2x512) | 1209-1228 tag(2x10) | 1229-1230 mem_rsp_ready | 1231 dcr_rsp_valid | 1232-1263 dcr_rsp_data
# port element 0 = first (MSB) half of each 2-port field; its valid bit = out[1] (mem_req_valid[0])
lines = []
def qual(bit, q):
    lines.append('%d %s' % (bit, ' '.join(map(str, q))))
# mem_req_valid[0]=out[1], mem_req_valid[1]=out[2]
q = [1]
for b in (3,):
    qual(b, q)
q = [2]
for b in (4,):
    qual(b, q)
for b in range(5, 69):
    qual(b, [1])
for b in range(69, 133):
    qual(b, [2])
for b in range(133, 159):
    qual(b, [1])
for b in range(159, 185):
    qual(b, [2])
for b in range(185, 697):
    qual(b, [1])
for b in range(697, 1209):
    qual(b, [2])
for b in range(1209, 1219):
    qual(b, [1])
for b in range(1219, 1229):
    qual(b, [2])
for b in range(1232, 1264):
    qual(b, [1231])
open(ROOT + '.agent/vortex_qualify.txt', 'w').write('\n'.join(lines) + '\n')
print('qualify lines', len(lines))
