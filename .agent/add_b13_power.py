"""B1.3：把功耗实测 + 手算对照写进报告。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

new = r"""
### C.8.3 B1.3 功耗：手算 ↔ report_power 实测对照

**工具实测**（`gate/logs/power-saifalpha.rpt`）：

```
设置：set_power_activity -global -activity 0.00473   （来自 SAIF，见 C.8.2）
      时钟 100 MHz，V=1.8 V，tt 25℃

Group           Internal    Switching   Leakage     Total
Sequential   6.8133e-04  5.8620e-06  1.9576e-09  6.8719e-04   49.0%
Combinational 1.7753e-04  2.7194e-04  1.0864e-07  4.4958e-04   32.1%
Clock         1.1979e-04  1.4538e-04  1.3148e-10  2.6517e-04   18.9%
Total         9.7865e-04  4.2318e-04  1.1073e-07  1.4019e-03  100.0%
```

**总计：1.402 mW**（内部 0.979 mW + 开关 0.423 mW + 漏电 0.0001 mW）

**手算（αCV²f）**：

```
C_wire = 4.72 pF（C.2 的布线电容）
C_pin  = 145,533 个负载 × 1.5 fF ≈ 218 pF（网表 .A/.B 等引脚的输入电容按 1.5 fF 估）
C_total ≈ 223 pF
α = 0.00473（SAIF）
V = 1.8 V，f = 100 MHz

P_switch = α · C · V² · f
         = 0.00473 × 223e-12 × 3.24 × 1e8
         = 0.341 mW       （工具实测开关：0.423 mW，差 −19%）
```

**偏差来源**：C_pin 是按 1.5 fF 估的（可查 liberty 的 pin cap 表得到准确值，
这一步没做）；工具里还包含 internal power（0.979 mW）——
αCV²f 模型不覆盖单元内部功耗，所以**总量不能直接比**，只能比"开关"这一项。

**结论**：开关功耗手算 0.341 mW vs 实测 0.423 mW（−19%）；
总功耗 1.402 mW（内部功耗占 70%）。
**充电模型只覆盖开关项，内部功耗需要 liberty 的 internal_power 表**——
这是一个"手算模型和工具的差在哪"的实例。
"""
if "C.8.3 B1.3 功耗" not in t:
    t = t + new
p.write_text(t, encoding="utf-8")
print("已补 C.8.3（功耗对照）")
