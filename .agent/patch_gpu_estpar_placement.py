from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/gpu_pipe_route.tcl')
t = p.read_text()
if 'estimate_parasitics -placement' in t:
    print('already'); raise SystemExit
old = "}\nrepair_timing -hold\ndetailed_placement"
new = "}\nestimate_parasitics -placement\nrepair_timing -hold\ndetailed_placement"
if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print('patched: estimate_parasitics -placement before post-antenna repair_timing -hold')
else:
    print('pattern not found')
