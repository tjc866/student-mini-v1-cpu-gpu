"""HANDOFF：流水线最新状态（q5_11 达标 8.25ns / q22 11.13ns）。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# D.2 流水线最新状态（提交 cd53277）

## 已完成（向量验证 0 失配）

| 模块 | 单级延时（快速 STA）| 目标 ≤9ns |
|---|---:|---|
| **int32_scale_to_q5_11_pipe v5** | **8.25 ns** | ✅ 达标 |
| **q22_requantize_int8_pipe v3** | **11.13 ns** | ❌ 差 2.1 ns |
| w8a8_mmio（接两个流水 + 读等待 pl_cnt=10）| — | 4741 向量 0 失配（151,717 周期）|

## q22 仍 11.13 ns —— 下一步

- v2（迭代拆比较/减法）→ 10.52 ns 没变
- v3（S0 再拆一级）→ 11.13 ns 没变
- **说明瓶颈是某个固定的大块**：很可能是 **S1 的 48→81 位桶形移位 + 31 位溢出比较**
- 看 `gate/pnr/sta_q22_requantize_int8_pipe.rpt` 定位后**再拆一级**（例：81 位桶形移位拆 2 级：先移 16 位再移低位）

## 流水线改动文件

- `sources/shared/rtl/q22_requantize_int8_pipe.sv`（v3，LAT=16 → 17 拍）
- `sources/shared/rtl/int32_scale_to_q5_11_pipe.sv`（v5，LAT=6 → 7 拍）
- `sources/shared/rtl/w8a8_mmio.sv`（接 pipe + `pl_cnt` 读等待）
- 向量测试台：`cpu/rtl/tb_pipe.sv`（wait 17）、`cpu/rtl/tb_pipe_q511.sv`（wait 7）
- 快速 STA 脚本：`gate/sta_q22_requantize_int8_pipe.tcl`、`gate/sta_int32_scale_to_q5_11_pipe.tcl`
- 综合脚本：`/tmp/q22.ys`、`/tmp/one.ys`（注意：one.ys 只针对当前模块，别复用错）

## 验证循环（约 1 分钟一轮）

```
Verilator 向量测试（10 秒）→ yosys 综合（30 秒）→ OpenSTA（5 秒）
```

## 达标之后

1. 用 `w8a8_mmio.sv` + 两个 pipe 重新综合（`/tmp/pipe2.ys` 之类）→ 全模块快速 STA
2. **P&R + 布线**（约 1 小时）：`gate/pnr/final_route.tcl`
3. 4741 向量 → 布线后网表门级比对（`gate/tb_vec_mmio.cpp`，需把 wait 调大）
4. 1000 题 RTL 重跑（确认加速比仍 ≥5%）
5. 更新报告 → D.2 的 4 分
"""
if "D.2 流水线最新状态（提交 cd53277）" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
