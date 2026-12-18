# -*- coding: utf-8 -*-
# Compare the 12 GPU NanoChat session tokens against the frozen records.
import re
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')

exp = {}
for line in (ROOT / 'gate/logs/nano-final-12.txt').read_text().splitlines():
    m = re.match(r'\s*([0-9a-f]{8})\s+(PASS|FAIL)\s+(\S+)\s+tokens=\[([0-9, ]+)\]', line)
    if m:
        exp[m.group(1)] = (m.group(3), [int(x) for x in m.group(4).split(',')])

got = {}
cur = None
for line in (ROOT / 'gate/logs/gpu-nano-12.txt').read_text().splitlines():
    m = re.match(r'== ([0-9a-f]{8}) rc=(\d+) ==', line)
    if m:
        cur = m.group(1); got.setdefault(cur, {'tokens': None, 'rc': m.group(2), 'status': None})
    m = re.match(r'tokens: ([\d ]+)$', line)
    if m and cur:
        got[cur]['tokens'] = [int(x) for x in m.group(1).split()]
    if line.startswith('status=') and cur:
        got[cur]['status'] = line

ok = 0
out = []
for h, (q, et) in exp.items():
    g = got.get(h, {})
    gt = g.get('tokens')
    match = (gt == et)
    ok += match
    out.append(f'{h}  {"PASS" if match else "FAIL"}  {q}  expected={et}  gpu={gt}  {g.get("status")}')
out.append(f'GPU 12 会话: 一致 {ok} / {len(exp)}')
(ROOT / 'gate/logs/gpu-nano-12-compare.txt').write_text('\n'.join(out) + '\n')
print('\n'.join(out))
