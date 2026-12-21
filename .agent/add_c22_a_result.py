from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
add = r"""
### GPU 集成 A 方案（w8a8 回 mul 流水线，按序）— 结果也不对

改法：`LATENCY_IMUL` 3 → 19（4 个平台分支全部）；`mul_valid_in` 恢复包含 w8a8；
把 `is_w8a8_op` 用同样 enable (`mul_ready_in`) 的 19 拍移位寄存器延迟，末端
`mul_result_final[i] = is_w8a8_d ? w8a8_result[i] : mul_result_out[i]`。

**GPU 1000 题结果**：
- 前 **10 题一致**，第 11 题起不符（`ops-result.txt` vs `gpu/evidence/ops-hardware.txt`）；
- `[VXDRV] Warning: CP has not retired a command in 10s`（命令处理器超时）；
- cycles=10,476,569（对照：旧硬件 31,659,309、软件 37,296,709）。

**根因判断**：lane 是**自由运行**的流水（每拍前进，无 enable），而 mul 流水的
`VX_shift_register` 的 `enable=mul_ready_in`——发生反压（mul_ready_in=0）时 shift register
停住、lane 继续走 → 两者失步 → 结果错。

**下一步修法**：给 lane 的流水加 enable（与 mul 流水同拍停）——要改 lane RTL →
重新 P&R 签核（~25 分钟）；或者让 mul 路径不停（有丢结果风险）。
"""
if 'GPU 集成 A 方案' not in t:
    t = t + add
    p.write_text(t, encoding='utf-8')
    print('C.22 A-approach result appended')
