
## 🎉 追加：优化后整芯片布线后网表 × 1000 题 — 0 失配（2026-12-19 20:07）

- **`gate/out-opt/gatesim.json`**：`cycles=100,845,160, checked_cycles=100,845,160, mismatched_cycles=0, races=0`；
  nets 144,205 / elements 136,945 / flops 6,670 / macros 14；`window.saif` 39.3 MB；回放 11:45→20:07（8h22m ≈ 3,340/s）
- 网表：`gate/pnr/unit_opt.v`（综合 129,190 cells + 14 宏 → P&R **12,217,490 µm² / 52% util**；
  **非流水** w8a8 = 交付版 34,571,201 拍那版；70 个宏引脚还原 `unit_opt_fixed.v`）
- 轨迹：`gate/soc/soc_trace_opt.txt`（E 100,845,160），来自 dc2ccfbd 的 1000 题 RTL（`STUDENT_CPU_COMPLETE count=1000`）
- 程序：`gate/work/program-opt/`（nets 144,205 / elements 136,945 / flops 6,670 / macros 14 / **undriven 0**）
- **A2 四处齐**：优化前 RTL ✓ / 优化后 RTL ✓ / 优化前整芯片布线后网表 ✓（109,998,624 事件 0 失配）/ **优化后整芯片布线后网表 ✓**（100,845,160 事件 0 失配）→ **系数 ×1.00**
- 报告：`cpu/REPORT.md` 新增 **§C.26**，改 A2 系数行（881）、§C.20 表（1789）、§8（629）、行 21；
  `优化最终报告-技术交底书.md` 四处测试行加“优化后布线后网表 ✓（整芯片 1000 题）”；**自评 98–99**
- 教训：**dc2ccfbd 是 12-10 的构建，用非流水 w8a8（commit 778f1bc 版）**；流水版（12-15 之后）等待拍不同，
  第一次误用流水版 RTL 综合 → 1.06M 处 271,210 失配 → 换 778f1bc 版重做后 0 失配
