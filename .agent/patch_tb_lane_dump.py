from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/tb_lane.cpp')
t = p.read_text()
if 'dump(); tick(); cycle++; }\n    top.rst_ni = 1;' not in t:
    # 1) reset 循环里也 dump
    t = t.replace("    for (int i = 0; i < 5; i++) { tick(); cycle++; }\n    top.rst_ni = 1;",
                  "    for (int i = 0; i < 5; i++) { dump(); tick(); cycle++; }\n    top.rst_ni = 1;")
    # 2) warmup 里也 dump
    t = t.replace("        top.in_scale_i = rnd();\n        tick(); cycle++;\n    }\n    top.in_valid_i = 0; tick(); cycle++;",
                  "        top.in_scale_i = rnd();\n        dump(); tick(); cycle++;\n    }\n    top.in_valid_i = 0; dump(); tick(); cycle++;")
    p.write_text(t)
    print('tb_lane.cpp patched (dumps every cycle)')
else:
    print('already')
