#!/usr/bin/env python3
"""B1.2：从布线后 SPEF 抽取连线参数 → 与 Elmore 手算对照。"""
import json
import re
import sys
from pathlib import Path

root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
spef = root / 'gate/pnr/unit_final.spef'
if not spef.exists():
    spef = root / 'gate/pnr/unit_gr.spef'
print('SPEF:', spef)
if not spef.exists():
    print('NO SPEF')
    sys.exit(1)

text = spef.read_text(encoding='utf-8', errors='ignore')
lines = text.splitlines()

nets = {}
cap_sum = {}
res_sum = {}
cur = None
mode = None
for ln in lines:
    s = ln.strip()
    if s.startswith('*D_NET'):
        p = s.split()
        cur = p[1]
        try:
            nets[cur] = float(p[2])
        except Exception:
            nets[cur] = 0.0
        cap_sum[cur] = 0.0
        res_sum[cur] = 0.0
        mode = 'net'
    elif s.startswith('*CAP'):
        mode = 'cap'
    elif s.startswith('*RES'):
        mode = 'res'
    elif s.startswith('*END'):
        mode = None
    elif mode == 'cap' and s and not s.startswith('*'):
        p = s.split()
        if len(p) >= 3:
            try:
                cap_sum[cur] += float(p[-1])
            except Exception:
                pass
    elif mode == 'res' and s and not s.startswith('*'):
        p = s.split()
        if len(p) >= 4:
            try:
                res_sum[cur] += float(p[-1])
            except Exception:
                pass

rows = sorted(nets.items(), key=lambda kv: -kv[1])
print(f'SPEF nets = {len(nets)}')
print('top 10 by total cap:')
for name, c in rows[:10]:
    print(f'  {name:24s} cap={c:.4g}  res_sum={res_sum.get(name,0):.4g}')

total_cap = sum(nets.values())
print(f'total cap from SPEF = {total_cap:.4g} pF')
print(f'手算总电容 = 4.72 pF')

out = {'nets': len(nets), 'total_cap_pF': total_cap, 'top10': []}
for name, c in rows[:10]:
    out['top10'].append({'name': name, 'cap_pF': c, 'res_ohm': res_sum.get(name, 0.0)})
if rows:
    name, c = rows[0]
    r = res_sum.get(name, 0.0)
    out['worst_elmore'] = {'name': name, 'cap_pF': c, 'res_ohm': r,
                           'elmore_ns': r * c / 2}
    print(f'worst net {name}: C={c:.4g} pF R={r:.4g} ohm -> R*C/2 = {r*c/2:.4g} ns')

(root / 'gate/logs/b12-spef.json').write_text(json.dumps(out, indent=2))
print('-> gate/logs/b12-spef.json')
