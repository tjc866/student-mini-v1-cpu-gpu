from pathlib import Path
import json, struct
vec = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/vectors/w8a8_vectors.txt').read_text().splitlines()
rows = [l.split() for l in vec if l and not l.startswith('#')]
print('rows', len(rows))
ops = {}
scales = {}
for r in rows:
    ops[r[0]] = ops.get(r[0], 0) + 1
    scales[r[2]] = scales.get(r[2], 0) + 1
print('ops', ops)
print('n scales', len(scales), sorted(scales)[:5])
# 1000 题的 scales
g = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/data/golden/vectors.jsonl').read_text().splitlines()
ss = set()
for l in g:
    d = json.loads(l)
    for k, v in d['inputs']['scales'].items():
        ss.add(v)
print('golden scales', sorted(ss))
import struct as st
gs = set()
for v in ss:
    gs.add(format(st.unpack('<I', st.pack('<f', v))[0], '08x'))
print('golden scale bits', sorted(gs))
print('match in vec?', {b: (b in scales) for b in gs})
