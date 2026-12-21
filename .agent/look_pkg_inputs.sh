#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== inputs.json 里的 lib 路径 ==="
python3 - <<'PY'
import json
d=json.load(open('physical/cpu/top/inputs.json'))
s=json.dumps(d, ensure_ascii=False)
import re
for m in sorted(set(re.findall(r'[\w./-]+\.(?:lib|lef|v)', s))): print(m)
PY
echo "=== physical/cpu/top/config ==="
ls physical/cpu/top/config | head -20
echo "=== 找 sram .lib 的路径字符串 ==="
grep -rhoE "[^\"']*sram[^\"']*\.lib" physical/cpu/top/config physical/cpu/top/inputs.json 2>/dev/null | sort -u | head -5
