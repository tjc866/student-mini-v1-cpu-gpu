import json
from pathlib import Path
R = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/integration/student-mini/release')
for name in ['process-graph-cpu-gpu.json', 'process-graph-cpu-accelerator.json']:
    p = R / name
    try:
        d = json.loads(p.read_text())
    except Exception as e:
        print(name, 'ERR', e); continue
    print('===', name, type(d), (list(d)[:5] if isinstance(d, dict) else len(d)))
    nodes = d.get('nodes') if isinstance(d, dict) else d
    if nodes:
        print('nodes:', len(nodes))
        for n in nodes[:20]:
            if isinstance(n, dict):
                print(' ', {k: (str(v)[:60]) for k, v in n.items() if k in ('id', 'name', 'script', 'kind', 'stage', 'output', 'inputs')})
            else:
                print(' ', str(n)[:80])
