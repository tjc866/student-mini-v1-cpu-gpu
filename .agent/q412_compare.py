# -*- coding: utf-8 -*-
# Compare the Q4.12 RTL outputs with the exact-integer reference and reproduce the C.16 statistics.
import re
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
rtl = {}
for l in (ROOT/'cpu/q412_rtl/q412_rtl_out.txt').read_text().splitlines():
    p = l.split()
    if len(p) == 4:
        rtl[int(p[0])] = int(p[1])
exp = {}
for l in (ROOT/'cpu/q412_rtl/q412_expected.txt').read_text().splitlines():
    p = l.split()
    if len(p) == 4:
        exp[int(p[0])] = int(p[1])
common = sorted(set(rtl) & set(exp))
rtl_s = [rtl[k] for k in sorted(rtl)]
exp_s = [exp[k] for k in sorted(exp)]
mis = [i for i in range(min(len(rtl_s), len(exp_s))) if rtl_s[i] != exp_s[i]]
print('rtl rows', len(rtl), 'exp rows', len(exp), 'mismatch', len(mis))
if mis:
    print('first bad', [(i, rtl_s[i], exp_s[i]) for i in mis[:5]])

# C.16 statistics: Q4.12 vs Q5.11 golden (op=0, st=0 rows)
def rne(x):
    f = int(x // 1); r = x - f
    return f + 1 if (r > 0.5 or (r == 0.5 and f % 2 == 1)) else f

rows = []
for ln in (ROOT/'cpu/vectors/w8a8_vectors.txt').read_text().splitlines():
    if not ln or ln.startswith('#'):
        continue
    op, vhex, shex, st, rhex = ln.split()
    if int(op) != 0 or int(st) != 0:
        continue
    rows.append(int(rhex, 16) & 0xffff)
sat = 0; ok = 0; bad = 0
for i, (_, q) in zip(range(len(rows)), rtl.items()):
    pass
# rtl dict is keyed by tb_vec index i (not w8a8 row number); map by order of op0st0 rows
rtl_vals = [v for k, v in sorted(rtl.items())]
print('rtl_vals', len(rtl_vals), 'golden rows', len(rows))
for q, g in zip(rtl_vals, rows):
    if abs(q) >= 16383:
        sat += 1
    else:
        # golden Q5.11 is signed 16-bit
        gs = g - 65536 if g >= 32768 else g
        if rne(q / 2.0) == gs:
            ok += 1
        else:
            bad += 1
print('Q4.12 RTL: checked=%d sat(|q|>=16383)=%d nonsat_ok=%d nonsat_bad=%d' % (len(rtl_vals), sat, ok, bad))
