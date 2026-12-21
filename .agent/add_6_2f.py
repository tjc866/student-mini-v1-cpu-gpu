"""把布线最终结果写进报告。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

new = r"""
### 6.2f 布线最终结果（25% 利用率，DRC 收敛）

**2026-12-15 13:25 → 15:36（2 小时 9 分）**，`gate/pnr/final_route.tcl`：

| 项 | 值 | 出处 |
|---|---|---|
| 利用率 | 25% | final_route.tcl |
| 布局面积 | **306,444 µm²** | `gate/logs/pnr-final-raw.log` |
| 优化迭代 | 第 5 轮后只剩 2 个违例 → 收敛 | 同上 |
| **DRC 违例** | **0**（`drc_final.rpt` 0 字节）| `gate/pnr/drc_final.rpt` |
| 过孔 | 406,483 | pnr-final-raw.log |
| **Setup WNS** | **−526.86 ns** ❌ | `gate/pnr/timing_final_max.rpt` |
| Hold | +0.036 ns ✅ | `gate/pnr/timing_final_min.rpt` |
| Recovery | +9.77 ns ✅ | 同上 |
| SPEF | ❌ 未生成（`RCX-0134 no extraction data`）| pnr-final-raw.log |
| DRT 运行时间 | 7780 s（2h09m）| 同上 |

**和布线前对比**：

| | 35% 利用率（未布线）| 25% 利用率（已布线）|
|---|---:|---:|
| 面积 | 306,411 µm² | 306,444 µm² |
| Setup WNS | −357.07 ns | **−526.86 ns** |
| DRC | 未布线 | **0** |

**为什么 WNS 变得更差（−357 → −527）**：
布线后的连线延时 + 25% 利用率下更长的互连（面积相同、密度更低）叠加，
主要路径还是那个 81 位组合除法（关键路径 535.86 ns）。

**D.2 的剩余差距**：DRC = 0 已满足，但**时序裕量 −526.86 ns 仍 < 0** →
需要把 81 位组合除法改成流水线（改 RTL、重跑 1000 题验证）。
"""
if "6.2f 布线最终结果" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("已补 6.2f")
else:
    print("已存在")
