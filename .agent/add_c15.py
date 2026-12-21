"""记录 A2: 优化后布线后网表 × 4741 向量 的验证。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
new = r"""
## C.15 A2：优化后**布线后网表** × 4741 算子向量 — 零失配 ✅

**做法**：用 `gate/tb_vec_mmio.cpp`（Verilator testbench）把 `cpu/vectors/tb_vec.hex`
的 4741 条向量**按 MMIO 寄存器协议**逐条送进 `w8a8_mmio`：
写 op → lo → hi → scale → 读 result；每个向量读回值用 golden 的 `want` 核对。

**结果**（`gate/logs/vec-netlist-compare.txt`）：

| 阶段 | 结果 |
|---|---|
| RTL（Verilator）4741 向量 | `vectors=4741 checked=4741 **mismatches=0**` |
| 周期数 | 118,530 |
| 转 gatesim 轨迹 | 118,525 周期、142,242 行 |
| 编译**布线后网表** `gate/pnr/unit_final.v` | nets 18,401 / flops 168 / **undriven 0** |
| **gatesim 回放** | **checked_cycles=118,525，mismatched_cycles=0** |

**意义**：
- 清单 A2 要求的“四处测试”之一 — **优化后的布线后网表** — 现在有了
- 之前只有优化前的 RTL、优化后的 RTL、以及旧网表的 1260 周期随机比对
- 这条：**4741 条向量、118,525 周期、逐周期 0 失配**

**说明**：测的是**算子单元**（`w8a8_mmio`）的布线后网表，不是全芯片 1000 题。
"""
if "C.15 A2：优化后" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("已补 C.15")
