#!/usr/bin/env python3
"""C.1 换格式实验：把 Q5.11（11 位小数）改成 Q4.12（12 位小数），用 4741 向量验证。

预测：Q4.12 = RNE(value*scale*4096)，饱和到 [-16384, 16383]；
      与 Q5.11（RNE(value*scale*2048)，饱和 [-32768, 32767]）相比：
      - 在非饱和区，Q4.12 ≈ 2 × Q5.11（差一个舍入）
      - 饱和区：Q5.11 到 32767 时 Q4.12 已溢出
"""
import struct
import math
from pathlib import Path

root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
vecs = []
for line in (root / 'cpu/vectors/w8a8_vectors.txt').read_text().splitlines():
    if not line or line.startswith('#'):
        continue
    op, vhex, shex, st, rhex = line.split()
    vecs.append((int(op), int(vhex, 16), int(shex, 16), int(st), int(rhex, 16)))
print('vectors:', len(vecs))

def frac(bits):  # float from bits
    return struct.unpack('f', struct.pack('I', bits))[0]

def rne(x):  # round half to even
    f = math.floor(x)
    r = x - f
    if r > 0.5 or (r == 0.5 and f % 2 == 1):
        return f + 1
    return f

checked = 0
nonsat_relation_ok = 0
nonsat_relation_bad = 0
sat_diff = 0
q511_match = 0
for op, v, s, st, want in vecs:
    if op != 0 or st != 0:
        continue
    scale = frac(s)
    value = v & 0xffffffff
    if value >= 0x80000000:
        value -= 0x100000000
    checked += 1
    # Q5.11
    x511 = value * scale * 2048.0
    q511 = max(-32768, min(32767, rne(x511)))
    if q511 & 0xffff == (want & 0xffff):
        q511_match += 1
    # Q4.12
    x412 = value * scale * 4096.0
    q412 = max(-16384, min(16383, rne(x412)))
    if abs(q412) >= 16383:
        sat_diff += 1
    else:
        # 预测：q511 在非饱和区 ≈ round(q412/2)
        pred = rne(q412 / 2.0)
        if pred == q511:
            nonsat_relation_ok += 1
        else:
            nonsat_relation_bad += 1

print(f'op=0,st=0: {checked}')
print(f'Q5.11 重现 golden: {q511_match}/{checked}')
print(f'Q4.12 非饱和区: 预测(round(Q412/2))==Q511: {nonsat_relation_ok} / 失配 {nonsat_relation_bad}')
print(f'Q4.12 饱和区: {sat_diff} 条')
