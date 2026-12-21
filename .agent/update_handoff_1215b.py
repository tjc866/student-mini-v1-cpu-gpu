"""HANDOFF 追加：布线完成 + B 部分补完 + 剩余工作。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# 2026-12-15 下午：布线完成 + 个人清单补写

## 布线结果（提交 a0c20f4）

| 项 | 值 |
|---|---|
| 利用率 | 25% |
| 面积 | 306,444 µm² |
| **DRC 违例** | **0**（`gate/pnr/drc_final.rpt` 0 字节）|
| 过孔 | 406,483 |
| Setup WNS | **−526.86 ns**（布线前 −357.07）|
| Hold | +0.036 ns ✓ |
| Recovery | +9.77 ns ✓ |
| 运行时间 | 7780 s（2h09m）|
| SPEF | 已生成 `gate/pnr/unit_gr.spef`（36 MB，57,890 nets，175.5 pF）|

脚本：`gate/pnr/final_route.tcl`；
SPEF：`estimate_parasitics -global_routing -spef_file`（不是 RCX 提取，缺规则文件）。

## 个人清单补写（按 清单-个人-设计与分析.md）

| 项 | 状态 | 证据 |
|---|---|---|
| B1.1 逐级手算 | ✅ | `gate/logs/b11-stage-compare.txt`（506 级）|
| B1.2 Elmore + SPEF | ✅ | `gate/logs/b12-spef.json`（最差网 0.867 ns）|
| B1.3 功耗 | ✅ | `gate/logs/power-saifalpha.rpt`（1.402 mW）|
| B1.4 偏差 | ✅ | 手算 365 vs STA 366.07 差 0.3% |
| B2.1/B2.2 预测验证 | ✅ | 1.82×/1.33× vs 实测 1.786×/1.324× |
| B2.3 取舍 | ✅ | 含面积/功耗两列 |
| B3 条件与正确性 | ✅ | |
| A3.2 开放问题 | ✅ | 验证集 8 题（`gate/logs/nano-open-questions.json`）|
| A3.4 讲清原因 | ✅ | C.7 |
| C 部分对照 | ✅ | C.11 |

## 仍缺（按分值）

| 项 | 分值 | 卡在哪 |
|---|---|---|
| **D.2 有效晋升** | 4 | **时序 −526.86 ns**（DRC 已 0）→ 需改 RTL：81 位组合除法 → 7 级/流水线 |
| **A2** 两处网表 | 4.8 | 需**全芯片**网表（目前只有 w8a8_mmio 单元网表）|
| **A3.5** Nano 网表 | 2 | 同上 |
| **D.4 GPU 小模型** | 2 | GPU 侧 Nano 基线对比未做 |

**下一步**：改 `q22_requantize_int8.sv` 的 81 位除法（结果只需 INT8 → 最多 8 位商 → 7 级迭代），
重跑向量 + 1000 题 + 重新综合/P&R（约 2 小时）→ 拿 D.2 的 4 分。

## 注意

- watcher 现在只有 1 个（避免并发 git/队列重复执行）
- 命令走 `.agent/queue/*.sh`（watcher 自动执行，不再弹审批）
- 直接 `wsl -e bash -c` 需审批（用户已给 danger-full-access）
- **Nano 权重**：`sources/build/student-mini/native-nano/87639.../ptq.npz`
- `soc_ai_labs.deepseek_v32` 缺失 → import 时注入 stub
"""
if "2026-12-15 下午：布线完成" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
