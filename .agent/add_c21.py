from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
new = r"""
## C.21 C 部分 5 分档自查表 + 补覆盖 scale 0x3c800000

### C.15b 补：4741 条向量没覆盖 0.015625 这个 scale

**发现**：1000 题使用的 6 个 scale 位模式为
`00000000`（0.0）、`37800000`（2^-16）、`3f800000`（1.0）、`47800000`（2^16）、
`bf800000`（-1.0）、`3c800000`（0.015625）。4741 条随机向量覆盖了其中 5 个，
**缺 `3c800000`（0.015625，就是 gate/up/intermediate/down/score/value 的缩放）**。

**补**：按同一格式生成 **284 条**该 scale 的补充向量（边界值 + 固定种子随机），
`gate/vec_scale_3c800000.hex`，用 `gate/tb_vec_mmio.cpp` 走同一流程：

| 阶段 | 结果 |
|---|---|
| RTL（Vivado 式 Verilator）| `vectors=284 checked=284 **mismatches=0**`，12,501 周期 |
| 轨迹 | 12,496 周期、8,330 行 |
| **布线后网表**（`gate/pnr/unit_pipe5i.v`，最新）| `cycles=12501 checked=12496 **mismatched=0**` |

（`gate/logs/scale-3c800000.txt`）

### 逐条自查（C 部分 5 分档 → 证据）

| 项 | 5 分档要求 | 证据位置 | 关键数字 |
|---|---|---|---|
| C.1 | 换一种格式/配置会怎样并验证 | §C.16（Q5.11→Q4.12）| 1373 条 op=0 向量：非饱和 144 对/24 错；饱和 0→1205 |
| C.2 | 据此预测改动能快多少并实测核对 | §C.12 + §C.19 | 预测 P3 1.82× / 实测 1.786×；流水线单级预测 ≤9 ns → 实测 6.97/5.84/6.72 ns |
| C.3 | 排除其他解释 + 写明测量边界 | §C.12 + §C.19 | 四组对照；排除 gatesim 假差异（assign/连线/时钟/复位 → dirty bug）；边界：零延迟、同轨迹 208,604 周期 |
| C.4 | 换设计/工艺还成立吗 + 可验证预测 | §C.12 + §C.19 | 手算 365 vs STA 366.07 ns；换工艺预测；pl_sr 22→15 拍应再快 ≈7% |
"""
if 'C.21 C 部分 5 分档自查表' not in t:
    t = t + new
    p.write_text(t, encoding='utf-8')
    print('C.21 appended')
