import json
from pathlib import Path
R = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/integration/student-mini/release')
d = json.loads((R / 'process-graph-cpu-gpu.json').read_text())
print('keys:', list(d))
for k, v in d.items():
    if isinstance(v, list):
        print(k, 'list len', len(v))
        if v and isinstance(v[0], dict):
            print('  sample keys:', list(v[0]))
    elif isinstance(v, dict):
        print(k, 'dict keys', list(v)[:10])
    else:
        print(k, '=', str(v)[:120])
