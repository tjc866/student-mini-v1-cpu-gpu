#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
python3 - <<'PY'
import json
d = json.loads(open('data/golden/vectors.jsonl').read().splitlines()[981])
print(d['case']['id'], d['case']['operator'], d['case']['scenario'], d['case']['shape'], 'seed', d['seed'])
print('golden out_bits', d['golden']['output_bits'][:8])
PY
echo "=== main.cpp options ==="
grep -n 'case_index\|-c \|"-w"\|parse_args' sources/third_party/src/vortex/tests/regression/w8a8ops/main.cpp | head -12
