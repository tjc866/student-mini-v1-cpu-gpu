"""HANDOFF：D.2 流水线当前状态 + 下一步。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# 2026-12-15 夜：D.2 流水线进行中（提交 83f99a9）

## 已完成

| 项 | 状态 |
|---|---|
| q22_requantize_int8_pipe（9 级流水，LAT=8）| 单级 **10.52 ns**，2293 向量 0 失配 |
| int32_scale_to_q5_11_pipe（v4，6 级，LAT=5）| 单级 **21.31 ns**，2434 向量 0 失配 |
| w8a8_mmio 接入两个流水模块 + 读等待（pl_cnt=10）| 4741 向量 MMIO 协议 **0 失配**，151,717 周期 |

## 瓶颈定位（快速 STA，`gate/sta_*.tcl`）

- **q5_11 流水线仍 21.31 ns** —— 在 **S4 级（96 位可变移位 + 减法）**：
  `ext >> rs`、`quo << rs`、`ext - (quo<<rs)`、`1 << (rs-1)` 都是 96 位操作。
- q22 流水线 10.52 ns（接近 9 ns）。
- 已试过、无效：`abc` 完整优化（OOM）、`abc -fast -D 8000`、`repair_timing -setup`。

## 下一步（怎么把 96 位移位降下来）

**重写 S4，避免 96 位操作**（结果只有 16 位、会饱和）：

1. `ext = {40'd0, prod}`，实际是 56 位乘积。
2. shift ≥ 0（0..4）→ `val = prod << shift`；若 `(prod >> (16-shift)) != 0` → 饱和。
3. shift < 0（rs 1..28）→
   - 饱和判定：`(prod >> (rs+15)) != 0`
   - 商 = `prod >> rs` 的低 16 位
   - 舍入 = `prod[rs-1]` 且（`prod[rs-2:0]` 非零 或 商[0]）
4. 这样只需 **56 位右移 + 位测试**，不用 96 位减法。

**或者**：把桶形移位拆成 2 个流水级（先移 16/8 位，再移 4/2/1 位）。

**验证链**：4741 向量（Verilator 10 秒）→ 综合（30 秒）→ 快速 STA（5 秒）。
**达标后**（≤ 9 ns）才做 P&R（~1 小时）。

## 当前 git / 环境

- HEAD：`83f99a9`
- 快速 STA 脚本：`gate/sta_pipe2.tcl`、`gate/sta_q22_requantize_int8_pipe.tcl`
- watcher 运行中；队列 `.agent/queue/*.sh` 自动执行（不用审批）
"""
if "D.2 流水线进行中（提交 83f99a9）" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
