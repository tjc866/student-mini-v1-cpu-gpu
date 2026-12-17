import re
from pathlib import Path
t = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v').read_text(errors='ignore')
# reg [msb:lsb] name [0:N];
pat = re.compile(r'reg\s*\[(\d+)\s*:\s*(\d+)\]\s*(\w+)\s*\[\s*0\s*:\s*(\d+)\s*\]')
for m in pat.finditer(t):
    w = int(m.group(1)) - int(m.group(2)) + 1
    depth = int(m.group(4)) + 1
    print(f'{m.group(3):35s} depth={depth:6d} width={w:3d}')
