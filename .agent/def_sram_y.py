#!/usr/bin/env bash
python3 - <<'PY'
import gzip, re
p='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/physical/cpu/top/6_final.def.gz'
# x 在 SRAM 范围内（186..940 µm）的所有标准单元的 y 分布，看 SRAM 占多高
ys=[]
with gzip.open(p,'rt',errors='ignore') as f:
    incom=False
    for line in f:
        if line.startswith('COMPONENTS'): incom=True; continue
        if line.startswith('END COMPONENTS'): break
        if not incom: continue
        m=re.search(r'^ *- (\S+) (\S+) \+ (?:FIXED|PLACED) \( (\d+) (\d+) \)', line)
        if not m: continue
        name, master, x, y = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
        if master.startswith('sky130') and 186500 <= x <= 939000:
            ys.append(y)
ys=[y for y in ys if y > 460000]
ys.sort()
print('count', len(ys))
print('first ys', ys[:5])
# 找缺口
import collections
if ys:
    buckets=collections.Counter(y//10000 for y in ys)
    for b in sorted(buckets):
        print(b*10, buckets[b])
PY
