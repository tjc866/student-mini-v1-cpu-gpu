import re
from pathlib import Path
L = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/soc-synth-full.log').read_text(errors='ignore')
i = L.find('Mapping memory \\storage in module')
print('idx', i)
if i >= 0:
    print(L[i:i+900])
print('---- count of "read port" lines mentioning storage:', L.count("read port `\\storage'"))
