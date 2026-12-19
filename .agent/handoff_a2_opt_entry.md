
## 追加：A2 补齐——优化后整芯片（1000 题固件，dc2ccfbd）网表 + 轨迹 + gatesim 启动（2026-12-19 10:55）

- 目的：A2 "四处" 里"优化后布线后网表"原来只有 `w8a8_mmio` 单元的 4741 向量；这条做整芯片 1000 题。
- cut（DFI）→ grain→quad → yosys：**93,161 cells + 14 宏**（`gate/soc/soc_opt_synth.v`）
- P&R：`gate/pnr/opt14_fast.tcl`（密度 0.25、`global_route … -allow_congestion`、两次 20 轮、**未做 hold 修复**）
  → `gate/pnr/unit_opt.v`（12,066,718 µm²、51% util）→ 70 引脚还原 → `unit_opt_fixed.v`
- gatesim 程序 `gate/work/program-opt/`：nets 112,952 / elements 103,809 / flops 8,553 / macros 14 / **undriven 0**
- 轨迹：给 dc2ccfbd 的 `sim_init.cpp` 打 trace 补丁、重编 Vsim，跑 1000 题 RTL（`STUDENT_CPU_COMPLETE count=1000`）
  → `gate/soc/soc_trace_opt.txt`（**E 100,845,160**，496,198 事件；raw 末尾被 kill 截断半行→丢掉最后一行后用最后完整事件+1 作 E）
- gatesim 回放 10:54 起（`gate/out-opt/`，`--ckpt` 每 500k）：100.8M 事件 ~9h → **ETA ~20:00**
- 脚本：`.agent/opt_a2_*.sh/py`、`.agent/opt_*`（由 nano 同款 sed 派生）
