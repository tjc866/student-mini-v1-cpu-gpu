# -*- coding: utf-8 -*-
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
for d in sorted((ROOT/'sources/build/student-mini/cpu').iterdir()):
    v = d/'soc/gateware/sim.v'
    if v.exists():
        t = v.read_text(errors='ignore')
        print(d.name[:8], 'w8a8' if 'w8a8_mmio' in t else '-', 'rom' if 'sim_rom' in t else '', d.stat().st_mtime)
