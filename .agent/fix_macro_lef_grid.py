import re
from pathlib import Path
src = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_sp_32x1024_w4.lef')
dst = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_sp_32x1024_w4_grid.lef')
t = src.read_text()

VERT = {'met2': 0.46, 'met4': 0.92}
HORZ = {'met3': 0.68, 'met5': 3.4}
GRID = 0.005

def snap(v):
    return round(round(v / GRID) * GRID, 3)

lines = t.splitlines(keepends=True)
out = []
cur_layer = None
widened = 0
snapped = 0
for line in lines:
    m = re.match(r'\s*LAYER\s+(\S+)\s*;', line)
    if m:
        cur_layer = m.group(1)
    m2 = re.match(r'(\s*RECT\s+)([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)(\s*;.*)', line)
    if m2:
        pre, x1, y1, x2, y2, post = m2.groups()
        x1f, y1f, x2f, y2f = float(x1), float(y1), float(x2), float(y2)
        if cur_layer in VERT:
            p = VERT[cur_layer]
            if x2f - x1f < p - 1e-9:
                c = (x1f + x2f) / 2
                x1f, x2f = c - p/2, c + p/2
                widened += 1
        if cur_layer in HORZ:
            p = HORZ[cur_layer]
            if y2f - y1f < p - 1e-9:
                c = (y1f + y2f) / 2
                y1f, y2f = c - p/2, c + p/2
                widened += 1
        n1, n2, n3, n4 = snap(x1f), snap(y1f), snap(x2f), snap(y2f)
        if (n1, n2, n3, n4) != (x1f, y1f, x2f, y2f):
            snapped += 1
        out.append(f"{pre}{n1:.3f} {n2:.3f} {n3:.3f} {n4:.3f}{post}")
        continue
    out.append(line)
dst.write_text(''.join(out))
print('widened:', widened, 'snapped:', snapped)
