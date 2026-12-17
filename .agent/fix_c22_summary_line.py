from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
old = '4. 时序：`en_i` 高扇出导致 −21 ns → P&R 里加 `repair_design` + `repair_timing -setup` → +0.3678。'
new = '4. 时序：`en_i` 高扇出导致 −21 ns → P&R 里加 `repair_design` + `repair_timing -setup` → +0.3678；后续修天线（+0.5506，hold −0.0311）再修 hold → 最终 **+2.6283 / +0.3881**。'
if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t, encoding='utf-8')
    print('updated')
else:
    print('MISS')
