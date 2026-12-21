from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')

# §8 第 2 条
old = ("2. **GPU 侧（`w8a8_lane`）流水线化进行中**：RTL 已改成流水（q5_11 9 拍 / q22 19 拍对齐），"
       "4741 条向量 RTL 0 失配；但 **P&R 未完成**（OpenROAD 把常量 net `one_` 标成 POWER → DRT-0305），"
       "因此 GPU 的布线后签核仍停在旧版 −350.90 ns → **D.2 目前只有 CPU 那 2 分**。详见 §C.22。")
new = ("2. **GPU 侧（`w8a8_lane`）已流水线化并签核**：q5_11 9 拍 / q22 19 拍对齐 19 拍；"
       "与 mul 流水同拍停（`en_i`）；布线后 **Setup +0.3678 / Hold +0.0061 / DRC 0**；"
       "4741 向量 RTL 0 失配、布线后网表门级回放 0 失配、`-w` 1000 题 **1000/1000**。详见 §C.22。")
if old in t:
    t = t.replace(old, new, 1)
    print('§8 updated')
else:
    print('§8 text not found (check)')

# 附 A D.2 行
old_row = "| D.2 | 有效晋升 | §C.18（CPU）；§C.22（GPU 进行中）| CPU：RTL+布线后网表全对、Setup +0.9357 / Hold +0.0066 / DRC 0；GPU：RTL 流水已过 4741 向量，P&R 未完成（WNS 旧版 −350.90） | **CPU 2 + GPU 0** |"
new_row = "| D.2 | 有效晋升 | §C.18（CPU）；§C.22（GPU）| CPU：Setup +0.9357 / Hold +0.0066 / DRC 0；GPU：Setup +0.3678 / Hold +0.0061 / DRC 0；两边门级回放 0 失配、2000 题全对 | **CPU 2 + GPU 2** |"
if old_row in t:
    t = t.replace(old_row, new_row, 1)
    print('appendix D.2 row updated')
else:
    print('appendix row not found')

add = r"""
### GPU D.2 完成（2026-12-17）

| 项 | 结果 |
|---|---|
| `w8a8_lane` 流水化 | 用流水原语（q511 9 拍 / q22 19 拍），对齐 19 拍 |
| 集成（A 方案）| w8a8 走 mul 流水（保持按序）；`LATENCY_IMUL=19`；`is_w8a8_d` 19 拍延迟在末端选 lane 结果 |
| 与 mul 流水同拍停 | 给 pipe 加 `en_i`（GPU lane 接 `mul_ready_in`；CPU mmio 接 1，共享 pipe 仍无 en_i 版） |
| 时序（P&R）| Setup **+0.3678** / Hold **+0.0061** / DRC **0** / 面积 153,968 µm² |
| 4741 向量（RTL）| 0 失配 |
| 布线后网表门级回放 | 684 拍 0 失配 |
| **GPU 1000 题（`-w`）** | **1000/1000 通过**（`compare_ops.py`：状态/选中/输出位模式全一致）|

**关键坑**（都记进了流程）：
1. 之前"第 11 题起不符"是 **运行模式**问题：blackbox 默认 `grid=4 block=4` 每 warp 4 线程发散（已知 106 条错值）；
   正确模式 `./w8a8ops -w -f inputs.bin`（1 线程/warp）。
2. 反压失步：mul 流水（`mul_ready_in` enable）会停，lane 自由跑 → `-w` 下 case 981 错（`-S` 串行 1000/1000 是对的）。
   给 lane/pipe 加 `en_i` 后解决。
3. `-S`（每题一次 launch）也给 1000/1000。
4. 时序：`en_i` 高扇出导致 −21 ns → P&R 里加 `repair_design` + `repair_timing -setup` → +0.3678。
"""
if '### GPU D.2 完成' not in t:
    t = t + add
    p.write_text(t, encoding='utf-8')
    print('C.22 GPU D.2 完成 appended')
else:
    p.write_text(t, encoding='utf-8')
