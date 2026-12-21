import json
from pathlib import Path
root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
g = json.loads((root/'data/golden/vectors.jsonl').read_text().splitlines()[10])
print('golden case10 id/op:', g['case']['id'], g['case']['operator'])
print('golden output_bits:', g['golden'].get('output_bits'))
print('golden output_values:', g['golden'].get('output_values'))
ours = (root/'sources/third_party/src/vortex/build/tests/regression/w8a8ops/ops-result.txt').read_text().splitlines()[10].split()
ref = (root/'gpu/evidence/ops-hardware.txt').read_text().splitlines()[10].split()
print('ours  bits:', ours[12:20])
print('ref   bits:', ref[12:20])
