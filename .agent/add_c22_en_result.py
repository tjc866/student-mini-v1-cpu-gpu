from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
add = r"""
### GPU 集成 A 方案 + en_i：仍然不对

- 给两个 `_pipe` 加 `en_i`（CPU `w8a8_mmio` 接 `1'b1`，GPU lane 接 `mul_ready_in`），
  lane 自己的延迟链也用 `en_i` gate；同步更新 `gpu/tb`、`gate/tb_lane.cpp`。
- RTL 单元向量仍 4741/0 失配 ✓。
- GPU 1000 题：`librtlsim.so` 在 03:50 重新编译（en_i 确实生效）→ **结果仍然第 11 题起不符**，
  `CP has not retired a command in 10s`，cycles 一模一样（10,476,569）→ 说明 en_i 没改变行为
  （`mul_ready_in` 可能一直为 1）→ **根因不是 stall 失步**。
- 待查方向：`LATENCY_IMUL` 19 会影响别处（`VX_om_mem` 用 `LATENCY_IMUL` 做调度等），
  或 w8a8 结果/header 的对齐另有问题。
"""
if 'GPU 集成 A 方案 + en_i' not in t:
    t = t + add
    p.write_text(t, encoding='utf-8')
    print('C.22 updated (en_i result)')
