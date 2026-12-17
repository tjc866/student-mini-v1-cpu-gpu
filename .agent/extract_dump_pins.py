from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/work/program-soc2/saifmap.txt')
cur = None
cur_pin = None
want = {}
targets = [
    'VexRiscv.dataCache_1.ways_0_data_symbol0.0.0.u_macro',
    'VexRiscv.dataCache_1.ways_0_data_symbol1.0.0.u_macro',
    'VexRiscv.dataCache_1.ways_0_data_symbol2.0.0.u_macro',
    'VexRiscv.dataCache_1.ways_0_data_symbol3.0.0.u_macro',
    'VexRiscv.dataCache_1.ways_0_tags.0.0.u_macro',
    'sram.0.0.u_macro',
]
rows = []
for line in p.open():
    line = line.rstrip('\n')
    if line.startswith('I '):
        cur = line[2:]
        cur_pin = None
        continue
    if line.startswith('P '):
        parts = line.split()
        if len(parts) == 3 and cur in targets:
            rows.append((cur, parts[1], parts[2]))
print('pins', len(rows))
# write a list of indices for dout1 and addr1 and csb1 of the symbol macros
out = []
by = {}
for inst, pin, idx in rows:
    by.setdefault(inst, {})[pin] = idx
for inst in targets:
    d = by.get(inst, {})
    pins = sorted(k for k in d if k.startswith('dout1') or k.startswith('addr1'))
    print(inst, len(pins), pins[:3])
    out.extend((inst, k, d[k]) for k in pins)
Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/dump_pins.txt').write_text(
    '\n'.join(f'{a} {b} {c}' for a, b, c in out))
print('wrote', len(out))
