# -*- coding: utf-8 -*-
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
s = io.open(ROOT + 'HANDOFF.md', encoding='utf-8').read()
marker = '\n## 追加：A3.2 CPU 开放问题在 CPU RTL 上 12/12 一致（2026-12-20 01:30）'
i = s.rfind(marker)
if i >= 0:
    s = s[:i]
good = io.open(ROOT + '.agent/handoff_cpu_open12_entry.md', encoding='utf-8').read()
if not good.startswith('\n'):
    good = '\n' + good
io.open(ROOT + 'HANDOFF.md', 'w', encoding='utf-8').write(s.rstrip('\n') + '\n' + good)
print('fixed, tail:')
print(io.open(ROOT + 'HANDOFF.md', encoding='utf-8').read()[-300:])
