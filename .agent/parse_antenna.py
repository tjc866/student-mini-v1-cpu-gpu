import re
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt')
bad = []
cur = None
net = None
with p.open(errors='ignore') as f:
    for line in f:
        if line.startswith('Net:'):
            net = line.split()[1]
        if 'Partial area ratio:' in line:
            try:
                v = float(line.split()[-1])
                cur = v
            except Exception:
                pass
        if 'Required ratio:' in line:
            try:
                r = float(line.split()[-3] if '(' in line else line.split()[-1])
            except Exception:
                try:
                    r = float(line.split()[2])
                except Exception:
                    continue
            if cur is not None and cur > r and r > 0:
                bad.append((net, cur, r))
print('violations lines:', len(bad))
for b in bad[:20]:
    print(b)
