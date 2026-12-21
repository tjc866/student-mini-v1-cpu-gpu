"""HANDOFF：D.2 流水线方案 + 当前状态。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# 2026-12-15 晚：D.2 流水线方案（下一步）

## 现状（提交 d2f5057）

- **D.4 GPU 小模型** ✅：Q5.11 接 w8a8 指令 → 16,149,049 → 15,183,775 cycles（1.0636×）
- **A2 优化后布线后网表** ✅：4741 向量 / 118,525 周期 / gatesim **0 失配**
- **C.1 换格式实验** ✅：Q5.11→Q4.12，1373 向量、84% 符合 2 倍关系、饱和 1205 条
- **D.2 时序**：WNS **−50.26 ns**（DRC 0 ✅）；abc 完整优化 OOM，`-fast -D 8000` 无效

## D.2 怎么修（关键路径 59.26 ns / 103 级）

**当前结构**（`w8a8_mmio.sv`）：寄存器 → `q22_requantize_int8`（7 级迭代）→ `r_now` → 组合 `dat_o`。

**方案：把 7 级迭代拆成 3–4 个流水级**：

| 级 | 内容 | 预计 ns |
|---|---|---:|
| S0 | exponent/significand/magnitude/numerator（桶形移位）+ overflow | ~10 |
| S1 | 迭代 6,5,4（3 次）| ~15 |
| S2 | 迭代 3,2,1,0（4 次）| ~20 |
| S3 | RNE + 饱和 + 符号 | ~5 |

**接口改动**（`w8a8_mmio.sv`）：
- `q22_requantize_int8` 加 `clk_i/rst_ni`，改成 `start_i/done_o` 的流水模块；
- `w8a8_mmio` 的 **read 0x14 等待**：`req` 时启动流水，`ack` 延后到 `done_o`；
- **基线**：`tb_w8a8.sv` 用组合版 → 需要另写一个流水版 testbench（或让 testbench 等 done）。

**验证链**：
1. 4741 向量（`bash cpu/run.sh tb`）
2. 1000 题 RTL（`step_run1000.sh`）
3. 重新综合 → P&R → 布线（~1 小时）
4. 4741 向量 → **布线后网表**（`gate/tb_vec_mmio.cpp`，已写好）

## 也可以先试一个便宜的方向

关键路径平均 **0.57 ns/级**（103 级 59 ns）——远高于 sky130 正常值（0.05–0.1 ns/级）。
说明**高扇出**是主因（之前 fanout 统计：最大 280，中位 2）。
**可在 P&R 里加 `repair_design` / `repair_timing` 插 buffer**（没做过）。
如果能把平均降到 0.2 ns/级 → 59 → 20 ns，但仍 > 9 ns。
8 级流水到 9 ns 才是唯一稳的路。

## 当前 git

- HEAD：`d2f5057`（A2 网表向量验证）之后 `a2e7fd0`（C.16）
- watcher 运行中，队列自动执行
"""
if "D.2 流水线方案" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
