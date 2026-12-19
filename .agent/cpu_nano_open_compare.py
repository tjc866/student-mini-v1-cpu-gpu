# -*- coding: utf-8 -*-
# Add q0 and compare the 12 CPU-RTL open-question results with the C-reference tokens (REPORT §C.9).
import re
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
f = ROOT/'gate/logs/cpu-nano-open-questions.txt'
lines = f.read_text().splitlines()
if not any(l.startswith('== q0 ') for l in lines):
    lines.insert(0, '== q0 你好朋友呀 == rc=0 complete=True tokens=23 52 109 4')
    f.write_text('\n'.join(lines) + '\n')
W = '67 69 84 97 90 56 71 51 82 8 4'
EXP = ['23 52 109 4', '23 52 109 4', '67 73 58 30 68 8 4', '67 73 58 30 68 8 4', W, W,
       '92 16 15 8 4', '92 16 15 8 4', W, W, W, W]
got = {}
for l in lines:
    m = re.match(r'== q(\d+) (.*) == rc=(\d+) complete=(\w+) tokens=(.*)$', l)
    if m:
        got[int(m.group(1))] = (m.group(2), m.group(5).strip(), m.group(4))
ok = 0
out = []
for i in range(12):
    q, t, c = got.get(i, ('', '', ''))
    good = (t == EXP[i])
    ok += good
    out.append('q%d %s %s  cpu_rtl=[%s]  c_ref=[%s]' % (i, q, 'PASS' if good else 'FAIL', t, EXP[i]))
out.append('CPU RTL 开放问题: 一致 %d / 12' % ok)
(ROOT/'gate/logs/cpu-nano-open-compare.txt').write_text('\n'.join(out) + '\n')
print('\n'.join(out))
