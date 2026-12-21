#!/usr/bin/env bash
python3 - <<'PY'
import re
p='/mnt/d/Tjc/deepseek/resources/app.asar'
data=open(p,'rb').read()
for kw in ['审批策略','审批模式','approvalPolicy','approval-policy','alwaysAsk','never','询问','preset.fullAccess','权限预设','会话权限','每会话','允许一次','总是允许']:
    idxs=[m.start() for m in re.finditer(re.escape(kw.encode('utf-8')), data)][:2]
    print(repr(kw), len(idxs))
    for i in idxs:
        seg=re.sub(r'\s+',' ',data[max(0,i-150):i+180].decode('utf-8','ignore'))
        print('   ...', seg[:280])
PY
