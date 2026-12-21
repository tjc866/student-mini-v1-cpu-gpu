from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/gpu_pipe_route.tcl')
t = p.read_text()
if 'repair_timing -setup' not in t:
    t = t.replace('estimate_parasitics -global_routing\nrepair_timing -hold',
                  'estimate_parasitics -global_routing\nrepair_timing -setup\nrepair_timing -hold', 1)
    p.write_text(t)
    print('added repair_timing -setup before repair_timing -hold')
else:
    print('already')
