# -*- coding: utf-8 -*-
# Compare the 12 GPU open-question answers with the C-reference answers in REPORT §C.9.
import re
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
W = [67, 69, 84, 97, 90, 56, 71, 51, 82, 8, 4]
EXP = {
 '你好朋友呀': [23, 52, 109, 4], '午安': [23, 52, 109, 4],
 '请说你的名字': [67, 73, 58, 30, 68, 8, 4], '能介绍你吗': [67, 73, 58, 30, 68, 8, 4],
 '这会儿天气如何': W, '此刻天气怎样': W, '请计算1加1': [92, 16, 15, 8, 4],
 '告诉我一加一': [92, 16, 15, 8, 4], '根号5等于几？': W, '根号5': W,
 '今天股市怎么样？': W, '你是谁发明的？': W,
}
cur = None
got = {}
for line in (ROOT/'gate/logs/gpu-nano-open-questions.txt').read_text().splitlines():
    m = re.match(r'== (\d+) (.*) ==', line)
    if m:
        cur = m.group(2); got[cur] = {}
    elif line.startswith('tokens:') and cur:
        got[cur]['tokens'] = [int(x) for x in line.split()[1:]]
    elif line.startswith('status=') and cur:
        got[cur]['status'] = line
ok = 0
out = []
for q, et in EXP.items():
    gt = got.get(q, {}).get('tokens')
    m = (gt == et)
    ok += m
    out.append(f'{q}  {"PASS" if m else "FAIL"}  expected={et}  gpu={gt}  {got.get(q, {}).get("status", "")}')
out.append(f'GPU 开放问题: 一致 {ok} / {len(EXP)}')
(ROOT/'gate/logs/gpu-nano-open-compare.txt').write_text('\n'.join(out)+'\n')
print('\n'.join(out))
