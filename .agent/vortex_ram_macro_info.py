# -*- coding: utf-8 -*-
# Inspect the 5 RAM blackbox types in Vortex_mapped.v: instance count, pins, bus widths.
import re
from collections import Counter, defaultdict
NET = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/syn/yosys/build_Vortex/out/Vortex_mapped.v'
txt = open(NET, errors='ignore').read()
print('size', len(txt))

# instance blocks of the blackbox cells
blocks = re.findall(r'\n  \\?(\$paramod\$[0-9a-f]+\\VX_(?:s|d)p_ram_asic)\s+\\?([^\s(]+)\s*\((.*?)\);', txt, re.S)
print('instances', len(blocks))
types = Counter(b[0] for b in blocks)
for t, n in types.items():
    print('TYPE', n, t)
bytype = {}
for t, inst, conn in blocks:
    if t not in bytype:
        pins = re.findall(r'\.(\w+)\(([^)]*)\)', conn)
        bytype[t] = dict(pin=dict(pins), inst=inst)
# wires
widths = {}
for m in re.finditer(r'\n  wire (\[[0-9]+:0\] )?\\([^\s;]+) ;', txt):
    rng, name = m.group(1), m.group(2)
    widths[name] = rng.strip() if rng else '1'
for t, d in bytype.items():
    print('=== ', t, d['inst'][:80])
    for p, net in d['pin'].items():
        net = net.strip()
        bit = None
        mm = re.match(r'(.*?)\s*\[(\d+)\]$', net)
        if mm:
            net = mm.group(1)
        w = widths.get(net)
        print('   pin %-6s wire=' % p, w if w else '?', ' net=', net[-60:])
