# -*- coding: utf-8 -*-
# Re-add the constant tie-offs using the ROUTED netlist's bit naming.
# OpenROAD renumbers buses from 0 (e.g. pre dat_in[141:60] -> routed dat_in[81:0]), so map by position.
import re, sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import student_mini_gatesim as g
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
pre = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull.v'), 'Vortex')
rt = g.parse_netlist(Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'), 'Vortex')

const_bits = []
for lhs, rhs in pre.assigns[:99999]:
    if len(lhs) != len(rhs):
        continue
    for a, b in zip(lhs, rhs):
        if b in ("1'b0", "1'b1"):
            const_bits.append((a, b[-1]))

def split_bit(name):
    m = re.match(r'(.*)\[(\d+)\]$', name)
    if not m:
        return name, None
    return m.group(1), int(m.group(2))

def map_bit(name):
    base, idx = split_bit(name)
    if idx is None:
        return name
    if base in pre.buses and base in rt.buses:
        hi, lo = pre.buses[base]
        rh, rl = rt.buses[base]
        if (hi - lo) == (rh - rl):
            return '%s[%d]' % (base, rh - (hi - idx))
    return name

mapped = [(map_bit(a), b) for a, b in const_bits]
# verify all target names exist in the routed bus decls / ports
rnames = set(rt.ports)
for n, (hi, lo) in rt.buses.items():
    for k in range(lo, hi + 1):
        rnames.add('%s[%d]' % (n, k))
    rnames.add(n)
bad = [a for a, _ in mapped if a not in rnames]
print('const', len(const_bits), 'still unmatched in routed names:', len(bad))
for a in bad[:5]:
    print('  ', a[-90:])

def vsel(name):
    m = re.match(r'(.*)\[(\d+)\]$', name)
    if not m:
        return '\\' + name + ' '
    base, idx = m.group(1), m.group(2)
    if re.match(r'^[A-Za-z_][\w$]*$', base):
        return base + '[' + idx + ']'
    return '\\' + base + ' [' + idx + ']'

lines = ['  assign %s = 1\'b%s;' % (vsel(a), b) for a, b in mapped]

p = Path(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v')
txt = p.read_text()
marker = '  // restored constant tie-offs (dropped by the OpenROAD netlist round-trip)\n'
m = txt.find(marker)
if m >= 0:
    endm = txt.rfind('\nendmodule')
    txt = txt[:m] + txt[endm:]
i = txt.rfind('\nendmodule')
txt = txt[:i] + '\n' + marker + '\n'.join(lines) + '\n' + txt[i:]
p.write_text(txt)
print('rewrote', len(lines), 'assigns')
