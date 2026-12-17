import re
from pathlib import Path
B = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware')
p = B / 'sim_init.cpp'
t = p.read_text()
old = 'if ((g_edge_count <= 8) || (g_edge_count >= 4158 && g_edge_count <= 4166)) {'
new = 'if ((g_edge_count <= 8) || (g_edge_count % 100 == 0 && g_edge_count <= 4300) || (g_edge_count >= 4158 && g_edge_count <= 4166)) {'
if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print('window extended to every-100')
else:
    print('cond not found')
