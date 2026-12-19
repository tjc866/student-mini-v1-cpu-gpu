# -*- coding: utf-8 -*-
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'

b1 = ('> \u26a0\ufe0f **\u5386\u53f2\u6587\u6863\uff082026-12-17 \u7248\uff09**\uff1a\u672c\u6587\u7684\u201c\u672a\u5b8c\u6210/\u00d70.85\u201d\u7b49\u8868\u8ff0\u5df2\u88ab\u540e\u7eed\u5de5\u4f5c\u53d6\u4ee3 \u2014\u2014 '
      '\u6700\u65b0\u7ed3\u679c\u89c1 `\u4f18\u5316\u6700\u7ec8\u62a5\u544a-\u6280\u672f\u4ea4\u5e95\u4e66.md` \u4e0e `cpu/REPORT.md`\uff08\u684c\u9762 `REPORT-\u5b8c\u6574\u7248.md`\uff09\uff1a'
      'A2 \u56db\u5904\uff08\u542b\u4f18\u5316\u524d/\u540e\u6574\u82af\u7247\u5e03\u7ebf\u540e\u7f51\u8868 1000 \u9898\uff0c\u00a7C.24\u3001\u00a7C.26\uff09\u3001A3.5 CPU\uff08\u00a7C.25\uff09\u3001GPU 12 \u4f1a\u8bdd + \u5f00\u653e\u95ee\u9898\u3001'
      'GPU \u4e8b\u52a1\u7ea7\uff08\u00a7C.27/C.28\uff09\u5747\u5df2\u8865\u9f50\uff1b\u81ea\u8bc4\u7ea6 98\u201399\u3002\n')

p = ROOT + '\u4f18\u5316\u6700\u7ec8\u62a5\u544a.md'
s = io.open(p, encoding='utf-8').read()
if '历史文档（2026-12-17 版）' not in s:
    lines = s.split('\n')
    # insert after the first 3 lines (title/title/blank)
    lines.insert(3, b1)
    io.open(p, 'w', encoding='utf-8').write('\n'.join(lines))
    print('banner added to 优化最终报告.md')

b2 = ('> \u26a0\ufe0f **\u5386\u53f2\u72b6\u6001\u5feb\u7167**\uff082026-12-12\uff09\uff1a\u6700\u65b0\u73b0\u72b6\u89c1 `HANDOFF.md` \u672b\u5c3e \u4e0e `cpu/REPORT.md`\uff08\u684c\u9762 `REPORT-\u5b8c\u6574\u7248.md`\uff09\u3002\n')
p2 = ROOT + 'STATUS.md'
s2 = io.open(p2, encoding='utf-8').read()
if '历史状态快照' not in s2:
    lines = s2.split('\n')
    lines.insert(1, b2)
    io.open(p2, 'w', encoding='utf-8').write('\n'.join(lines))
    print('banner added to STATUS.md')
