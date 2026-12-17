import json
from pathlib import Path
d = json.loads(Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/work/program/summary.json').read_text())
print('macros:', d.get('macros'))
for m in d.get('macro_instances', []):
    print(m)
