from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/full_route.tcl')
t = p.read_text()

# lattices
PX, PY, Q = 60.25, 78.76, 15.64
def snap(v, o):
    import math
    return o + math.ceil((v - o) / Q) * Q

cols = [snap(107.17, PX) + i * 860.2 for i in range(6)]   # 55 quanta apart
rows = [snap(422.84, PY), snap(1800.0, PY), snap(3180.0, PY)]

names = [
 'VexRiscv.IBusCachedPlugin_cache.banks_0.0.0.u_macro',
 'VexRiscv.IBusCachedPlugin_cache.ways_0_tags.0.0.u_macro',
 'VexRiscv.dataCache_1.ways_0_data_symbol0.0.0.u_macro',
 'VexRiscv.dataCache_1.ways_0_data_symbol1.0.0.u_macro',
 'VexRiscv.dataCache_1.ways_0_data_symbol2.0.0.u_macro',
 'VexRiscv.dataCache_1.ways_0_data_symbol3.0.0.u_macro',
 'VexRiscv.dataCache_1.ways_0_tags.0.0.u_macro',
 'data_mem_quad0.0.0.u_macro', 'data_mem_quad0.0.1.u_macro',
 'data_mem_quad1.0.0.u_macro', 'data_mem_quad1.0.1.u_macro',
 'data_mem_quad2.0.0.u_macro', 'data_mem_quad2.0.1.u_macro',
 'data_mem_quad3.0.0.u_macro', 'data_mem_quad3.0.1.u_macro',
 'sram.0.0.u_macro', 'sram_1.0.0.u_macro', 'tag_mem.0.0.u_macro',
]
lines = []
idx = 0
for r in range(3):
    for c in range(6):
        nm = names[idx]; idx += 1
        lines.append(f'place_macro -macro_name {{{nm}}} -location [list {cols[c]:.2f} {rows[r]:.2f}] -orientation R0')

# replace all existing place_macro lines with the snapped ones
out = []
done = False
for line in t.splitlines():
    if line.startswith('place_macro'):
        if not done:
            out.extend(lines)
            done = True
        continue
    out.append(line)
p.write_text('\n'.join(out) + '\n')
print('placements snapped; cols:', [round(x, 2) for x in cols], 'rows:', [round(y, 2) for y in rows])
