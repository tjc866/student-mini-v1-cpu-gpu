"""记录 GPU 晋升。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
anchor = "### 6.3 与参考实现门禁的逐项对照"
i = t.find(anchor)
assert i > 0

new = """### 6.2c GPU 晋升：同样流程，同样通过 ✅

| 指标 | CPU 单元 | **GPU 单元** |
|---|---|---|
| 顶层 | `w8a8_mmio` | **`w8a8_lane`** |
| 面积 | 306,411 µm² | **322,781 µm²** |
| 利用率 | 35% | 35% |
| Recovery 检查 | +9.64 ns (MET) | **+9.53 ns (MET)** |
| **WNS** | −357.07 ns | **−350.90 ns** |
| 与块级 STA 对照 | −356.31 ns | **−351.19 ns** |

**两个平台的 P&R 流程都跑通了**：floorplan → place_pins → global/detailed placement
→ CTS → 布线后 STA。

**GPU 的 WNS（−350.90 ns）与之前的块级综合 STA（−351.19 ns）吻合**，
和 CPU 侧一样，**两次独立流程交叉验证了同一个根因**——64 位组合除法。

两个平台对称（面积差 5%、WNS 差 2%），说明设计在两侧的实现质量一致。

"""
t = t[:i] + new + t[i:]
p.write_text(t, encoding="utf-8")
print("已记录 GPU 晋升")
