# -*- coding: utf-8 -*-
# Add a minimal manifest.json to each hand-built open-question image (for run_student_mini_native_cpu.py).
import hashlib, json
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
for d in sorted((ROOT/'gate/logs/nano-q').glob('q*')):
    if not (d/'image.bin').exists():
        continue
    h = hashlib.sha256((d/'image.bin').read_bytes()).hexdigest()
    m = {'contains_expected_tokens': False, 'image_sha256': h, 'bindings': {}}
    (d/'manifest.json').write_text(json.dumps(m, indent=2) + '\n')
    print(d.name, h[:12])
