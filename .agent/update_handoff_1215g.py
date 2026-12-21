"""HANDOFF：D.2 流水线已集成、时序达标（无布线）、P&R 与 1000 题在跑。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# D.2 流水线：集成完成，P&R 与 1000 题在跑（提交 2d447f2）

## 关键结果

| 项 | 值 |
|---|---|
| q22_requantize_int8_pipe（19 级，v5）| **6.97 ns** |
| int32_scale_to_q5_11_pipe（7 级，v5）| **8.25 ns** |
| **w8a8_mmio 集成（无布线快速 STA）** | **8.26 ns，slack +1.60 ns（MET）** |
| 4741 向量（MMIO 协议）| **0 失配**，208,609 周期 |
| 1000 题 RTL | 在跑（`gate/logs/run1000-pipe-raw.log`）|
| P&R（流水线网表 `w8a8_mmio_pipe5.v`）| 在跑（`gate/logs/pnr-pipe5-raw.log`）|

## 流水线要点（踩过的坑）

- q22：7 次迭代每次拆「比较 + 减法」两级；S0 输入寄存；S1 预处理；S2 桶形移位单独一级；S3 溢出比较
- q5_11：8×24 部分积（4 个）→ 两两求和 → 乘积 → 窄移位（56 位右移 + 半位/sticky 舍入，**不要 96 位列操作**）→ 舍入
- **w8a8_mmio 的 `pl_cnt` 必须是 5 位**（原来 4 位，`4'd20` 被截断成 4 → 结果全错）
- 读等待：`pl_cnt = 22`（q22 流水 19 拍）
- `sources/integration/litex/soc.py` 源列表要加两个 pipe 文件

## 还在跑的东西（结束时要看）

1. `gate/logs/run1000-pipe-raw.log` —— 1000 题结果（对比基线 45.79M → 优化 34.57M，确认加速 ≥5%）
2. `gate/logs/pnr-pipe5-raw.log` —— P&R；结束后看
   `gate/pnr/timing_pipe5_max.rpt`、`drc_pipe5.rpt`
   - WNS ≥ 0 + DRC 0 → D.2 时序达标
   - 若 WNS 略负 → 再看 `sta_pipe5.rpt` 路径，继续拆该级

## P&R 结束后的收尾

1. 4741 向量 → 布线后网表门级（`gate/tb_vec_mmio.cpp` + gatesim）
2. 更新报告（C.15 网表验证 + D.2 时序）
3. `verify_all.sh` 复跑
"""
if "D.2 流水线：集成完成，P&R 与 1000 题在跑" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
