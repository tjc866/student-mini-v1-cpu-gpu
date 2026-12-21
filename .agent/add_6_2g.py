"""记录时序优化结果。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

new = r"""
### 6.2g 时序优化：81 位组合除法 → 7 级恢复除法（2026-12-15 16:52–17:44）

**问题**：`q22_requantize_int8.sv` 用 81 位组合除法（81 级迭代），
关键路径 535.86 ns（布线后），WNS −526.86 ns。

**改动**（`sources/shared/rtl/q22_requantize_int8.sv`）：

- 结果饱和到 INT8 → 商最多 7 位；
- 先判溢出：`numerator >= significand << 7` → 饱和；
- 否则只做 **7 级恢复除法**（商 7 位），再做 RNE ties-to-even。

**验证**：4741 条向量 → `4727 checked, 0 mismatches, PASS`（`tb_w8a8`）。

**重新综合 + P&R + 布线结果（25% 利用率）**：

| 指标 | 旧 | 新 |
|---|---:|---:|
| 综合后单元数 | 49,062 | **17,965**（−63%）|
| 面积 | 306,444 µm² | **95,734 µm²**（−69%）|
| **Setup WNS** | −526.86 ns | **−50.26 ns**（10× 改善）|
| 关键路径 | 506 级 / 535.86 ns | **103 级 / 59.26 ns** |
| DRC | 0 | **0** |
| Hold | +0.036 ns | +0.039 ns ✓ |
| Recovery | +9.77 ns | +9.82 ns ✓ |
| 布线时间 | 2h09 | **52 分钟** |

**仍差**：WNS −50.26 ns（100 MHz 周期 10 ns，路径 59.26 ns + 输出 1 ns）。
下一步：把除法/移位再切成流水线或加一个等待周期（接口要变），或提高时钟周期。

**说明**：`q22_requantize_int8_new.sv` 是同一份新 RTL 的副本（git 里两份都在）。
"""
if "6.2g 时序优化" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("已补 6.2g")
else:
    print("已存在")
