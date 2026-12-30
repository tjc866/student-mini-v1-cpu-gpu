# -*- coding: utf-8 -*-
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
p = ROOT / 'cpu/REPORT.md'
t = p.read_text()
assert t.count('GPU 墙钟比 CPU 快 1.89×（见第 11 节）。') == 1
t = t.replace('GPU 墙钟比 CPU 快 1.89×（见第 11 节）。', 'GPU 墙钟比 CPU 快 1.84×（76.5 ms / 41.5 ms；见第 11 节）。')
p.write_text(t)
p = ROOT / '交付说明.md'
t = p.read_text()
assert t.count('GPU（Vortex 1c2w4t）') == 1
t = t.replace('GPU（Vortex 1c2w4t）', 'GPU（Vortex 1c4w4t，4 warp × 4 thread）')
p.write_text(t)
print('typos fixed')
