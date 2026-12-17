import re
from pathlib import Path
t = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/soc-dump-mems.log').read_text(errors='ignore')
# find blocks: cell $mem_v2 <name>\n ... parameter \SIZE <n> ...
blocks = re.split(r'\ncell \$mem_v2 ', t)
print('blocks:', len(blocks) - 1)
for b in blocks[1:]:
    name = b.split('\n', 1)[0].strip()
    def g(k):
        m = re.search(r'parameter \\' + k + r' (\S+)', b)
        return m.group(1) if m else '?'
    print(f'{name.replace(chr(92),"")}  SIZE={g("SIZE")} WIDTH={g("WIDTH")} ABITS={g("ABITS")} RD={g("RD_PORTS")} WR={g("WR_PORTS")}')
