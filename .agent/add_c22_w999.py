from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
add = r"""
### GPU 集成 A 方案（正确运行模式 `-w`）：999/1000 —— 只差 1 题上下文相关

**重要修正**：之前"第 11 题起不符"是**运行配置**问题，不是 RTL：
`gpu/step_ops1000.sh` 走 blackbox 默认 `grid=4 block=4`，而"每 warp 4 线程会 divergent → 106 条错值"是已知问题；
证据（ops-hardware/ops-software）来自 `./w8a8ops -w f inputs.bin`（1 线程/warp）。用 `-w` 重跑后：

| 配置 | 结果 |
|---|---|
| 组合 lane + `LATENCY_IMUL=3`（原始）| 12 题 12/12；参考证据 1000/1000 ✓ |
| **A 方案（流水 lane 19 拍 + `LATENCY_IMUL=19` + `is_w8a8_d` 末端选 lane 结果）** | 12/12；**1000 题 999/1000** |

**唯一失败：ordinal 981**（P3-MINI-33，reset-recovery，`reset_and_reissue=true`）：
期望 `[15691,48309,15462,15566]`，实际 `[15716,48259,15535,15596]`。
**单独运行这一题 → 正确**；970..991 的 22 题切片 → 全对 → **与上下文/规模有关**（1000 题全跑时才错）。

**另外**：`git show` 重定向把 4 个未跟踪的 vortex 文件截成 0 字节（VX_alu_muldiv / VX_platform / 两个 pipe），
已从 vortex 自己的 git 恢复上游版 + 重新加回我们的 w8a8 集成（A 方案），并把 vortex 改动提交到 vortex 仓库（`1579c10`）。

**下一步待查**：全量 1000 题时第 981 题的错误 —— 怀疑与 `mul_ready_in` 反压（mul 流水停而 lane 自由跑）有关
（en_i 方案能对齐但时序 −21 ns）；或用 `-S`（serial 模式）先验证是否与并发有关。
"""
if '999/1000 —— 只差 1 题上下文相关' not in t:
    t = t + add
    p.write_text(t, encoding='utf-8')
    print('C.22 updated')
