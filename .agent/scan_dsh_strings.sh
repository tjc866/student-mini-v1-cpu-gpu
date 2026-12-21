#!/usr/bin/env bash
cd /mnt/d/Tjc/deepseek/resources || exit 1
python3 - <<'PY'
import re
p='/mnt/d/Tjc/deepseek/resources/app.asar'
data=open(p,'rb').read()
print('size', len(data))
for kw in ['审批','权限模式','自动批准','完全访问','允许所有','permission mode','autoApprove','auto-approve','approvalMode','sandbox_permissions','danger-full-access']:
    idxs=[m.start() for m in re.finditer(re.escape(kw.encode('utf-8')), data)][:3]
    print(repr(kw), len(idxs), idxs)
    for i in idxs[:2]:
        seg=data[max(0,i-160):i+200].decode('utf-8','ignore')
        seg=re.sub(r'\s+',' ',seg)
        print('   ...', seg[:300])
PY
