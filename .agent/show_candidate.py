# -*- coding: utf-8 -*-
import json, hashlib
from pathlib import Path
D = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/native-nano/876398eac822028468e275044f350988a847429d5c3a2f3aed2be1e74ca47572')
c = json.loads((D/'candidate.json').read_text())
print('lineage keys', list(c['lineage']))
print('qat', c['lineage']['qat'])
print('fp32', c['lineage']['fp32'])
print('files', {p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:16] for p in D.iterdir() if p.is_file()})
