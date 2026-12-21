#!/usr/bin/env bash
python3 - <<'PY'
import gzip, re
p='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/physical/cpu/top/6_final.def.gz'
# 解析 COMPONENTS 段里 x in [186000,940000], y in [900000,1600000] 的单元数
lo_x,hi_x=186000,940000
lo_y,hi_y=900000,1600000
n=0; ys=[]
with gzip.open(p,'rt',errors='ignore') as f:
    incom=False
    for line in f:
        if line.startswith('COMPONENTS'): incom=True; continue
        if line.startswith('END COMPONENTS'): break
        if not incom: continue
        m=re.search(r'\+ (?:FIXED|PLACED) \( (\d+) (\d+) \)', line)
        if m:
            x,y=int(m.group(1)),int(m.group(2))
            if lo_x<=x<=hi_x and lo_y<=y<=hi_y and 'storage' not in line and 'rom_bank' not in line:
                n+=1; ys.append(y)
print('cells in sram-top band:', n)
if ys:
    ys.sort(); print('y min/max:', ys[0], ys[-1], '->', ys[0]/1000, ys[-1]/1000)
PY
