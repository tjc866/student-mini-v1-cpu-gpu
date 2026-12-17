import json
from pathlib import Path
R = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/integration/student-mini/release')
d = json.loads((R / 'process-graph-cpu-gpu.json').read_text())
for m in d.get('modules', []):
    print('MODULE', m.get('n'), m.get('title'))
    def walk(c, ind=2):
        for ch in c:
            print(' ' * ind, ch.get('n'), '|', str(ch.get('title'))[:50], '|', str(ch.get('short'))[:40])
            if ch.get('children'):
                walk(ch['children'], ind + 2)
    walk(m.get('children', []))
