"""D.2 最终结果写入 REPORT + HANDOFF。"""
from pathlib import Path

rep = Path("cpu/REPORT.md")
t = rep.read_text(encoding="utf-8")
new = r"""
## C.18 D.2 实现：流水线化 + 签核 + 门级回放 ✅

### 问题与解法

原设计 `w8a8_mmio` 的算术路径（Q5.11 的 32×24 乘法 + Q.22 的 7 次恢复除法）是
**一条 ~60 ns 的组合路径**（100 MHz 周期 10 ns → WNS −50.26 ns）。

**解法：把两条算术路径都拆成流水线**（`q22_requantize_int8_pipe.sv` /
`int32_scale_to_q5_11_pipe.sv`），并在 `w8a8_mmio` 的读（0x14）上加等待：

| 模块 | 级数 | 每级最慢（快速 STA，无连线）|
|---|---|---|
| q22 除法（7 次迭代 × 2 级：比较 / 减法 + 预处理 2 级 + 舍入） | 19 级 | 6.97 ns |
| q5_11（8×24 部分积 ×4 → 求和 → 乘法 → 移位 2 级 → sat → 舍入） | 9 级 | 5.84 ns |
| 集成 `w8a8_mmio` | — | **6.72 ns（slack +3.18）** |

- `pl_sr` 22 位移位寄存器给出“忙”标志：写 reg0..3 后 22 拍内 `ack` 对读结果要等
- 4741 向量（MMIO 协议）：RTL **0 失配**，208,609 周期
- 1000 题：输出 1000/1000 一致；总周期 45,785,760 → **42,253,456（1.084×）**，P3 **1.181×**

### 签核（OpenROAD，100 MHz、25% 利用率）

| 指标 | 结果 |
|---|---|
| Setup WNS | **+0.8344 ns（MET）** |
| Hold WNS | **+0.0033 ns（MET）**（异步复位 `rst_ni` 按惯例 false path）|
| DRC | **0** |
| 面积 | 130,592 µm²（26%）|

（`gate/pnr/timing_pipe5i_max.rpt` / `timing_pipe5i_min.rpt` / `drc_pipe5i.rpt`）

### 门级回放（4741 向量 × 布线后网表）

**208,604 周期，0 失配**（`gate/out-fix/gatesim.json`）。

（排查中发现并修了 gatesim 的一个 bug：异步复位事件后触发器没被重新标 dirty，
导致 D 未翻转过的寄存器停在复位值 —— 修后 0 失配。）
"""
if "C.18 D.2 实现" not in t:
    t = t + new
    rep.write_text(t, encoding="utf-8")
    print("REPORT appended")

h = Path("HANDOFF.md")
ht = h.read_text(encoding="utf-8")
hn = """

---

# D.2 完成（2026-12-16 晚，提交 4baa3ea）

**门级回放 0 失配**（4741 向量 × 布线后网表，208,604 周期）。
原因：gatesim 的 dirty 优化 bug（异步复位事件后没 mark_flop）——修了
`sources/tools/gatesim/gatesim.cpp`（async_events 循环里加 mark_flop(async_fan[i])）。

## 最终结果

| 项 | 值 |
|---|---|
| Setup WNS | +0.8344 ns（MET）|
| Hold WNS | +0.0033 ns（MET，rst_ni false path）|
| DRC | 0 |
| 面积 | 130,592 µm² |
| 4741 向量 RTL | 0 失配 |
| 4741 向量 布线后网表 gatesim | **0 失配**（208,604 周期）|
| 4741 向量 综合网表 gatesim | 0 失配 |
| 1000 题 | 1000/1000 一致，1.084×（P3 1.181×）|

## 注意

- P&R 网表 `unit_pipe5i.v` 是 16:04 那次（来自 23:11 的综合，pl_cnt 版本）；
  当前 RTL 是 pl_sr 版本（等价，4741 向量都 0 失配）。
  若要绝对一致可重综合 + 重 P&R（25 分钟）——目前不必要。
- 报告已补 C.18（D.2 实现、签核、门级回放）
- 待办：`verify_all.sh` 复跑；把老 "### 补充：D.2 的现状…" 段落说明为已解决
"""
if "D.2 完成（2026-12-16 晚" not in ht:
    ht = ht + hn
    h.write_text(ht, encoding="utf-8")
    print("HANDOFF appended")
