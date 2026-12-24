# -*- coding: utf-8 -*-
import re, os
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
docs = ['cpu/REPORT.md', '优化最终报告-技术交底书.md', '交付说明.md', 'gpu/README.md']
pat = re.compile(r'`([^`\n]+)`')
paths = set()
for d in docs:
    txt = open(os.path.join(ROOT, d), errors='ignore').read()
    for m in pat.finditer(txt):
        s = m.group(1).strip().rstrip('.,;')
        if ('/' in s or re.search(r'\.(json|log|txt|rpt|v|sv|py|sh|md|svg|spef|lib|lef|saif)$', s)) and not s.startswith('http'):
            if '*' in s or '<' in s or '>' in s or ' ' in s or '：' in s:
                continue
            paths.add(s)
bytop = {}
rows = []
for s in paths:
    fp = os.path.join(ROOT, s)
    if not os.path.exists(fp):
        continue
    if os.path.isdir(fp):
        continue
    sz = os.path.getsize(fp)
    top = s.split('/')[0]
    bytop[top] = bytop.get(top, 0) + sz
    rows.append((sz, s))
rows.sort(reverse=True)
print('by top dir:')
for k, v in sorted(bytop.items(), key=lambda kv: -kv[1]):
    print('  %-12s %.1f MB' % (k, v / 1e6))
print('biggest 25 cited files:')
for sz, s in rows[:25]:
    print('  %7.1f MB %s' % (sz / 1e6, s))
