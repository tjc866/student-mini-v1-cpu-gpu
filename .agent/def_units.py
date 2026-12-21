#!/usr/bin/env bash
python3 - <<'PY'
import gzip, re
p='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/physical/cpu/top/6_final.def.gz'
with gzip.open(p,'rt',errors='ignore') as f:
    for i,line in enumerate(f):
        if 'UNITS' in line or 'DIEAREA' in line: print(line.strip())
        if i>150000: break
with gzip.open(p,'rt',errors='ignore') as f:
    kept=0
    for line in f:
        if line.startswith('COMPONENTS'): break
    for line in f:
        if line.startswith('END COMPONENTS'): break
        m=re.search(r'\+ (?:FIXED|PLACED) \( (\d+) (\d+) \)', line)
        if m:
            x,y=int(m.group(1)),int(m.group(2))
            if 186000<=x<=940000 and 900000<=y<=1600000:
                print('sample:', line.strip()[:120]); kept+=1
                if kept>=5: break
PY
