#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
python3 - <<'PY'
import json
for p in ['physical/cpu/top/completion.json','physical/cpu/top/reaudit-of/completion.json','physical/cpu/top/inputs.json']:
    try:
        d=json.load(open(p))
        print('='*10, p)
        s=json.dumps(d, ensure_ascii=False, indent=1)
        print(s[:2000])
    except Exception as e:
        print(p, 'ERR', e)
PY
