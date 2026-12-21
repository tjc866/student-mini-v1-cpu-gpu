from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
old = "| D.2 | 有效晋升 | §C.18（CPU）；§C.22（GPU 进行中）| CPU：RTL+布线后网表全对、Setup **+0.9357** / Hold **+0.0066** / DRC **0**；**GPU：RTL 流水已过 4741 向量，P&R 未完成（WNS 旧版 −350.90）** | **CPU 2 + GPU 0** |"
new = "| D.2 | 有效晋升 | §C.18（CPU）；§C.22（GPU）| CPU：Setup **+0.9357** / Hold **+0.0066** / DRC **0**（门级 0 失配）；GPU：Setup **+0.3678** / Hold **+0.0061** / DRC **0**（4741 向量 0 失配、门级 0 失配）；两边 2000 题全对 | **CPU 2 + GPU 2** |"
if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t, encoding='utf-8')
    print('updated')
else:
    print('not found')
