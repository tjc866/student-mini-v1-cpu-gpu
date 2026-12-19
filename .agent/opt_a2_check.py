# -*- coding: utf-8 -*-
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
D = ROOT/'sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe/soc/gateware'
print('exists', D.exists())
print([p.name for p in D.iterdir()][:20])
t = (D/'sim.v').read_text(errors='ignore')
print('dfi rddata', t.count('build_soc_coursesimsoc_dfi_p0_rddata'))
print('grain', t.count('data_mem_grain'), 'quad', t.count('data_mem_quad'))
print('new_banks_read_data3', t.count('new_banks_read_data3'))
print('w8a8', t.count('w8a8_mmio'))
print('Vsim exists', (D/'obj_dir/Vsim').exists(), 'sim_init', (D/'sim_init.cpp').exists())
