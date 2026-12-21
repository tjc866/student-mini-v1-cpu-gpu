from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
add = r"""
### GPU 集成 en_i 尝试失败 + 回退

- 给两个 `_pipe` 加 `en_i`（CPU 接 `1'b1`、GPU lane 接 `mul_ready_in`）后重新综合 + P&R：
  **时序崩了：Setup −21.4552 ns / Hold −0.1203 ns（VIOLATED）**（en_i 的 mux 把 enable 路径变成关键路径）；DRC=0。
- GPU 1000 题：**仍然第 11 题起不符**（`librtlsim.so` 已重编译 03:50）→ en_i 没修好功能。
- **已回退**：RTL（pipes / mmio / lane / tb / vortex）回到 en_i 之前；P&R 输出回到之前签核通过的那版
  （Setup **+0.9015** / Hold **+0.0066** / DRC 0，`unit_gpupipe.v` @ 23:21）。
- 记录：GPU 集成（A 方案）仍**未解决**；GPU D.2 = 0。
"""
if 'GPU 集成 en_i 尝试失败' not in t:
    t = t + add
    p.write_text(t, encoding='utf-8')
    print('C.22 en_i failure recorded')
