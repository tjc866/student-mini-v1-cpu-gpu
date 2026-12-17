import re
from pathlib import Path
src = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/soc_baseline_synth.v')
dst = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/soc_baseline_synth_clean.v')
lines = src.read_text().splitlines(keepends=True)
out = []
i = 0
removed = 0
while i < len(lines):
    line = lines[i]
    if line.lstrip().startswith('always @'):
        # scan to matching 'end' of the outer block
        j = i
        depth = 0
        found_begin = False
        while j < len(lines):
            l = lines[j]
            if 'begin' in l:
                depth += 1; found_begin = True
            if l.strip().startswith('end'):
                depth -= 1
            if found_begin and depth <= 0:
                break
            j += 1
        block = ''.join(lines[i:j+1])
        if 'assert' in block or '$write' in block:
            removed += 1
            i = j + 1
            continue
    out.append(line)
    i += 1
dst.write_text(''.join(out))
print('removed always blocks:', removed)
