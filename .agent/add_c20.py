from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
new = r"""
## C.20 整芯片物理的现状核查（2026-12-16 晚补）

**目的**：把“还缺什么”查实（之前 §6.2/§8 只写了“缺 SRAM 宏的 LIB”）。

### 查到的（都是事实）

| 项 | 结论 |
|---|---|
| 整芯片**基线**布线后网表 | ✅ **课程包自带**：`physical/cpu/top/6_final.v.gz`（57,360 个 sky130 单元，无 w8a8）、
`6_final.def.gz`、`6_final.spef.gz`、`6_final.sdc`，`completion.json` = `PLATFORM_PHYSICAL_ROUTE_STAGE_PASS` |
| 整芯片**优化后**网表 | ❌ **不存在**（我们只综合/布线了 `w8a8_mmio` 单元）|
| 作者的整芯片物理流程 | ❌ 不在包里（`config.mk` 里的路径指作者机器：`/mnt/c/Users/admin/...`、`/home/soclab/...`）|
| 整芯片约束 | ✅ `sources/integration/student-mini/cpu_constraint.sdc`；`config.mk`：DIE 5200×4600、CORE 20..5180 / 20..4580、PLACE_DENSITY 0.30 |
| ROM 宏 LEF/LIB（25 个）| ✅ `physical/cpu/rom-bank-XX/abstract/*.lef.gz`、`*_typ.lib.gz` |
| **SRAM 宏 LIB** | ❌ 机器上没有（搜了 Downloads 的 `.7z`（只有源码仓库 1130 个文件）、PDK 的 `sky130_sram_macros`（4 个宏但型号不是 `vortex_sp_32x1024_w4`））|
| 鉴权/审查脚本 | ✅ `sources/scripts/audit_student_mini_route.py`（查 WNS≥0 / DRC=0 / antenna=0 / 单 10 ns 时钟）|
| 优化后 SoC 的 RTL | ✅ `sources/build/.../soc/gateware/sim.v`（含 w8a8）|

### 因此“四面测”还缺什么

| 四处 | 状态 |
|---|---|
| 优化前 RTL | ✅ 1000/1000 |
| **优化前 布线后网表** | ⚠️ **网表有**（包里的 `6_final.v.gz`）；**没在它上面跑过 1000 题**（整芯片门级仿真，45.79M 周期）|
| 优化后 RTL | ✅ 1000/1000 |
| **优化后 布线后网表** | ⚠️ 只有 **`w8a8_mmio` 单元**的布线后网表（4741 算子向量，0 失配）；**整芯片没有** |
| A3.5 Nano 在布线后网表上 | ❌ 需要整芯片优化后网表 |

### 还缺的三个条件（按代价排序）

1. **整芯片“优化后”网表** ← 要重综合整颗 SoC（LiteX + VexRiscv + LiteDRAM + w8a8）；作者的 ORFS 流程不在包里
2. **整芯片布线后网表上跑 1000 题** ← 门级仿真（用 Verilator + 从 liberty 生成的简化单元模型）
3. **SRAM 宏真 LIB** ← 只能自写近似（已做）
"""
if 'C.20 整芯片物理的现状核查' not in t:
    t = t + new
    p.write_text(t, encoding='utf-8')
    print('C.20 appended')
