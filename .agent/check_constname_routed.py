# -*- coding: utf-8 -*-
import re, sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
pre = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
const_bits = []
for lhs, rhs in pre.assigns:
    if len(lhs) != len(rhs):
        continue
    for a, b in zip(lhs, rhs):
        if b in ("1'b0", "1'b1"):
            const_bits.append(a)
rt = open(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v', errors='ignore').read()
for a in const_bits[:6]:
    m = re.match(r'(.*)\[(\d+)\]$', a)
    if not m:
        print('??', a[:80]); continue
    base, idx = m.group(1), m.group(2)
    vname = ('\\' + base + ' ' if not re.match(r'^[A-Za-z_][\w$]*$', base) else base)
    pat = vname + ' [' + idx + ']' if vname.startswith('\\') else vname + '[' + idx + ']'
    # presence of the wire declaration
    decl = 'wire [' in rt and (('\\' + base + ' ;') in rt or (base + ' ;') in rt)
    print('%-12s idx=%s found_sel=%s decl=%s' % (base[-24:], idx, pat in rt, decl))
