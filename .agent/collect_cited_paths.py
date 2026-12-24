# -*- coding: utf-8 -*-
import re, os, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
docs = ['cpu/REPORT.md', '优化最终报告-技术交底书.md', '交付说明.md', 'gpu/README.md', 'HANDOFF.md']
pat = re.compile(r'`([^`\n]+)`')
paths = {}
for d in docs:
    p = os.path.join(ROOT, d)
    if not os.path.exists(p):
        continue
    txt = open(p, errors='ignore').read()
    for m in pat.finditer(txt):
        s = m.group(1).strip()
        if ('/' in s or re.search(r'\.(json|log|txt|rpt|v|sv|py|sh|md|svg|svg|spef|lib|lef)$', s)) and not s.startswith('http'):
            s = s.rstrip('.,;')
            if '*' in s or '<' in s or '>' in s or ' ' in s or '：' in s:
                continue
            paths.setdefault(s, 0)
            paths[s] += 1
missing = []
rows = []
for s, n in sorted(paths.items(), key=lambda kv: -kv[1]):
    fp = os.path.join(ROOT, s)
    if os.path.exists(fp):
        if os.path.isdir(fp):
            rows.append((n, 'DIR', s))
        else:
            rows.append((n, os.path.getsize(fp), s))
    else:
        missing.append((n, s))
print('cited existing:', len(rows), 'missing:', len(missing))
tot = 0
for n, sz, s in rows:
    if isinstance(sz, int):
        tot += sz
print('total bytes of cited files:', tot)
for n, sz, s in rows[:80]:
    print('%4d %-12s %s' % (n, sz if sz == 'DIR' else '%.1fM' % (sz / 1e6), s))
print('---- missing (first 30)')
for n, s in missing[:30]:
    print('  ', n, s)
