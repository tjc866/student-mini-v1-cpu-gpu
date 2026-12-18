import re
from pathlib import Path
t = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/init_nano.txt').read_text(errors='ignore')
lines = t.splitlines()
cur_init = None
rows = []
for i, l in enumerate(lines):
    m = re.match(r"\s*attribute \\init (\d+)'([01xz]+)\s*$", l)
    if m:
        cur_init = (int(m.group(1)), m.group(2))
        continue
    m2 = re.match(r"\s*wire (?:width (\d+) )?(?:input \d+|output \d+ )?\\(\S+)\s*$", l)
    if m2 and cur_init is not None:
        rows.append((m2.group(2), cur_init[0], cur_init[1]))
        cur_init = None
print('init wires:', len(rows))
nonzero = [r for r in rows if any(c == '1' for c in r[2])]
print('nonzero init wires:', len(nonzero))
for r in nonzero[:20]:
    print(r[0], r[1], r[2][:40])
Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/init_list_nano.txt').write_text(
    '\n'.join(f'{n} {w} {v}' for n, w, v in rows))
