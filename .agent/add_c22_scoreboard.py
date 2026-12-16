from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
add = r"""
### GPU 集成延迟：第一次尝试失败（scoreboard 断言）

`VX_alu_muldiv` 的改法：w8a8 不再进 mul 流水线；lane 的 out_valid 单独走第三路 stream
（header 延迟 19 拍）进 `rsp_buf`（NUM_INPUTS 2→3），`execute_if.ready` 对该路用 arb 的 ready。
P&R 与门级回放已在这一版 lane 上验证过（Setup +0.9015 / Hold +0.0066 / DRC 0 / 684 拍 0 失配）。

**GPU 1000 题仿真**结果：构建通过（先把两个 `_pipe` 源文件放进 `vortex/hw/rtl/core/`），
仿真触发 `VX_scoreboard.sv:261` 断言：

```
invalid writeback register: wid=0, PC=0x21149cdc, tmask=1101, rd=3 (#0)
```

**原因（初判）**：Vortex 的 scoreboard 要求**按序写回**；走独立 stream 后 w8a8 的结果会
晚 19 拍到达、相对后续 mul/div 写回乱序 → 触发断言。

**还没修的方向**（下一步要做）：
1. 让 w8a8 仍走 mul 路径（保持按序），把 `LATENCY_IMUL` 提到 19；
   w8a8 的结果在末端从 lane 输出取（而不是在发出时采）；
2. 或在 w8a8 在途的 19 拍里**阻塞 issue**（`execute_if.ready=0`）保持按序——但会损失性能
   （GPU 的 1.178× 可能降到 0.1% 以下，需要实测）。
"""
if 'GPU 集成延迟：第一次尝试失败' not in t:
    t = t + add
    p.write_text(t, encoding='utf-8')
    print('C.22 updated with scoreboard finding')
else:
    print('already')
