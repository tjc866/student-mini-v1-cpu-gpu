"""HANDOFF：D.2 流水线已完成 · 保存状态。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# 2026-12-15 23:36 保存点：D.2 流水线完成（未跑布线）

## 结果

| 项 | 值 |
|---|---|
| q22_requantize_int8_pipe v5（19 级）| 单级 **6.97 ns**；2293 向量 0 失配 |
| int32_scale_to_q5_11_pipe v8（9 级）| 单级 **5.84 ns**；2434 向量 0 失配 |
| w8a8_mmio 集成（无布线快速 STA）| **6.72 ns，slack +3.18 ns（MET）** |
| 4741 向量（MMIO 协议）| **0 失配**，208,609 周期 |
| 1000 题 | 输出**1000/1000 一致**，总周期 45,785,760 → **42,253,456**（**1.084×**），P3 **1.181×** |
| 上一次布线（v5 的 q5_11）| WNS **−1.42 ns**，DRC **0**，面积 118,242 µm² |

## 怎么做到的（关键）

- q22：迭代拆「比较/减法」→ 预处理拆两级 → 桶形移位单独一级 → 溢出比较一级（共 19 拍）
- q5_11：8×24 部分积 ×4 → 求和 2 级 → 乘积 → 大移位 / 小移位 2 级 → sat/hb/sticky →
  加一+饱和 → 输出（共 9 拍）
- **`pl_cnt` 必须 5 位**（4 位时 `4'd20` 被截断）
- 读等待 `pl_cnt=22`

## 下一步（新会话直接做）

1. **重跑 P&R**（网表 `gate/unit/w8a8_mmio_pipe5.v` 已是最新 v8 综合结果）：
   ```
   cd gate/pnr && nohup setsid timeout -k 10 9000 $(OR) -no_init -exit gate/pnr/pipeline_route.tcl &
   ```
   看 `gate/pnr/timing_pipe5_max.rpt` 的 WNS（目标 ≥ 0）与 `drc_pipe5.rpt`（0）
2. 若 WNS ≥ 0 → **D.2 的 4 分**：
   - 4741 向量 → 布线后网表 gatesim（`gate/tb_vec_mmio.cpp` + `gatesim`，wait 已 40）
   - 更新报告（D.2 段 + C.15）
3. 若 WNS 还差一点 → 看 `timing_pipe5_max.rpt` 的关键路径拆该级（一轮 ~1 分钟）
4. `verify_all.sh` 复跑
"""
if "2026-12-15 23:36 保存点" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
