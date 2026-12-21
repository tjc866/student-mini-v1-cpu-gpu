#!/usr/bin/env bash
python3 - <<'PY'
import struct
from pathlib import Path
root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
ours = (root/'sources/third_party/src/vortex/build/tests/regression/w8a8ops/ops-result.txt').read_text().splitlines()
ref = (root/'gpu/evidence/ops-hardware.txt').read_text().splitlines()
def bits(line):
    p = line.split()
    return p[12:20] if len(p) > 20 else p
print('ours case10 bits:', bits(ours[10]))
print('ref  case10 bits:', bits(ref[10]))
# 是否等于某个参考行
for i, r in enumerate(ref):
    if r.split()[12:20] == ours[10].split()[12:20]:
        print('ours case10 == ref line', i)
# 输入 record 10
inp = (root/'sources/third_party/src/vortex/build/tests/regression/w8a8ops/inputs.bin').read_bytes()
rec = inp[10*1936:11*1936]
print('input record 10 first 64 bytes:', rec[:64].hex())
# 与 case 9 的输入差异
rec9 = inp[9*1936:10*1936]
print('same as case9?', rec == rec9)
# 打印 case 10 输入的各字段（按 1936/…）看看
print('len', len(rec))
PY
