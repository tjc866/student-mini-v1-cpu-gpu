import re
from pathlib import Path
log = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/soc-baseline-synth.log').read_text(errors='ignore')
# lines: Mapping memory \NAME in module \sim: (...) then created N $dff cells ... width W
pat = re.compile(r'Mapping memory \\(\S+) in module \\sim:.*?created (\d+) \$dff cells.*?width (\d+)', re.S)
for m in pat.finditer(log):
    print(m.group(1), 'depth=', m.group(2), 'width=', m.group(3))
print('---')
for m in re.finditer(r'Mapping memory \\(\S+)', log):
    print(m.group(1))
