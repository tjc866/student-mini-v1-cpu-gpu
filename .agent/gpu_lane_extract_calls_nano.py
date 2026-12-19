# -*- coding: utf-8 -*-
# Extract the in_valid lane transactions (value, scale) per lane from the Vortex dump.
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
src = ROOT/'gate/logs/w8a8_lane_dump_nano.txt'
calls = {}
cur_cycle = None
seen = {}
for line in src.read_text().splitlines():
    p = line.split()
    if len(p) != 10:
        continue
    cyc = int(p[0]); lane = int(p[1]); rst = int(p[2]); en = int(p[3]); iv = int(p[4])
    val = p[5]; sc = p[6]
    if iv != 1:
        continue
    calls.setdefault(lane, []).append((cyc, val, sc))
outdir = ROOT/'gate/logs'
for lane in sorted(calls):
    lst = calls[lane]
    (outdir/('gpu_lane_calls_nano_%d.txt' % lane)).write_text('\n'.join('%d %s %s' % (c, v, s) for c, v, s in lst) + '\n')
    print('lane', lane, 'calls', len(lst), 'first', lst[0], 'last', lst[-1])
print('total', sum(len(v) for v in calls.values()))
