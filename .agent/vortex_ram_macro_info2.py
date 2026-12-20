# -*- coding: utf-8 -*-
# Extract RAM blackbox pin widths per type in Vortex_mapped.v.
import re
NET = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/syn/yosys/build_Vortex/out/Vortex_mapped.v'
txt = open(NET, errors='ignore').read()
blocks = re.findall(r'\n  \\?(\$paramod\$[0-9a-f]+\\VX_(?:s|d)p_ram_asic)\s+\\?([^\s(]+)\s*\((.*?)\);', txt, re.S)
print('instances', len(blocks))

widths = {}
for m in re.finditer(r'\n  wire\s+(?:\[(\d+):0\]\s+)?\\?([^\s;]+)\s*;', txt):
    widths[m.group(2)] = (int(m.group(1)) + 1) if m.group(1) else 1
print('wire decls', len(widths))

def base_of(net):
    net = net.strip()
    m = re.match(r'(.*?)\s*\[\d+(?::\d+)?\]\s*$', net)
    if m:
        net = m.group(1)
    return net.rstrip('} ').strip().lstrip('\\')

seen = {}
counts = {}
for t, inst, conn in blocks:
    counts[t] = counts.get(t, 0) + 1
    pins = re.findall(r'\.(\w+)\(([^)]*)\)', conn)
    if t in seen:
        continue
    info = {}
    for p, net in pins:
        b = base_of(net)
        info[p] = (b, widths.get(b))
    seen[t] = info

for t, info in seen.items():
    print('=== %s  (instances=%d)' % (t, counts[t]))
    for p, (b, w) in info.items():
        print('   %-6s width=%s  net=...%s' % (p, w, b[-50:]))
