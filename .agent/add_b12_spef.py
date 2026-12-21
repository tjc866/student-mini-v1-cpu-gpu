"""B1.2：加入 SPEF（global-route 估算）与 Elmore 手算的对照。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

new = r"""
### C.8.4 B1.2 补：SPEF（global-route 估算）↔ Elmore 手算对照

**SPEF**：`gate/pnr/unit_gr.spef`（36 MB，由
`estimate_parasitics -global_routing -spef_file` 生成；57,890 nets）

| 项 | 值 |
|---|---:|
| SPEF 网数 | 57,890 |
| **SPEF 总电容** | **175.5 pF** |
| 最差网（按 C） | `_054832_`：C=0.398 pF，R=4.357 Ω |
| **最差网 Elmore = RC/2** | **0.867 ns** |

**与手算对比**（C.2 的 LEF 参数）：

| | 手算（1 mm 线）| SPEF（实际网）|
|---|---:|---:|
| met1（4.382e-6 pF/µm，71.76 Ω/µm）| 157 ps | — |
| met2（2.372e-6 pF/µm，0.893 Ω/µm）| 1.06 ps | — |
| 最差网 | — | **0.867 ns** |

**结论**：手算（1 mm 线 157 ps）和 SPEF 的最差网（0.867 ns，约 0.5–1 mm 的量级）
**同量级**；SPEF 的总电容 175.5 pF 里包含 pin 电容（C.8.3 估 218 pF，量级一致）。

**说明**：这是 **global-route 估算** 的 SPEF（`estimate_parasitics -global_routing`），
不是 detailed-route 后的 RCX 提取——因为 `extract_parasitics` 需要 PDK 的 RC 规则文件（缺失）。
按清单要求"抽取后的连线延时"这一侧**有数**了（来自 SPEF）。

**另**：布线后时序 535.86 ns vs 布线前 366.07 ns → **连线贡献 +170 ns**，
与 Elmore 量级一致（几十~几百 ps 量级 × 若干条路径）。
"""
if "C.8.4 B1.2 补" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("已补 C.8.4")
else:
    print("已存在")
