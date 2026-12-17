import sys
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts')
import importlib.util
spec = importlib.util.spec_from_file_location('gs', '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts/student_mini_gatesim.py')
gs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gs)

from pathlib import Path
nl = gs.parse_netlist(Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/unit_full_fixed.v'), 'sim')
for cell, inst, pins in nl.instances:
    if cell == 'vortex_sp_32x1024_w4':
        print(inst)
        for p, bits in pins.items():
            print('  ', p, len(bits), bits[:2])
        break

# also shapes
import re
m = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/models/vortex_sp_32x1024_w4.v')
print('shape', gs.macro_shape(m))
