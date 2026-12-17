from pathlib import Path
import re
root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
names = {}
for line in (root / 'gate/work/program-soc-orig/names.txt').open():
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]

# find fetch pc bits
pcs = {}
for n, i in names.items():
    m = re.search(r'fetchPc_pc\[(\d+)\]$', n)
    if m:
        pcs[int(m.group(1))] = i
print('pc bits found:', len(pcs))
if pcs:
    Path('/tmp/pc_ids.txt').write_text('\n'.join(f'{b} {i}' for b, i in sorted(pcs.items())))
    print('example:', sorted(pcs.items())[:2])
# also list some VexRiscv-prefixed names to confirm naming
vv = [n for n in names if 'VexRiscv' in n][:5]
print('sample VexRiscv names:', vv)
