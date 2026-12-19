
## 追加：优化后整芯片回放 — 第一次失配 → 定位 w8a8 RTL 版本 → 重跑 0 失配（2026-12-19 11:52）

- **第一次回放**（11:06 检查点）：cursor 561,319 时 0 失配，到 1,062,339 时 **271,210 失配** →
  定位：**dc2ccfbd 构建是 2026-12-10 的**（`sim.v` 时间 2026-12-10 15:08），用的是**非流水**的 w8a8 RTL
  （commit `778f1bc` 版 `w8a8_mmio.sv` / `q22_requantize_int8.sv`）；我综合时读的是 12-15 之后的**流水版**
  （`sources/shared/rtl/w8a8_mmio.sv` + `*_pipe.sv`）→ 时序/等待拍不同 → 失配
- **修正**：`git show 778f1bc:sources/shared/rtl/{w8a8_mmio.sv,q22_requantize_int8.sv}` → `gate/soc/rtl_778f/`，
  综合脚本改读这两个（`opt_a2_synth_dec10.sh`）→ **129,190 cells + 14 宏**（非流水组合除法更大）
  → strip → P&R（`opt14_fast.tcl`，11:44 完成）→ `unit_opt.v`（**12,217,490 µm² / 52% util**）
  → 70 宏引脚还原 `unit_opt_fixed.v` → gatesim 编译 `program-opt`（nets 144,205 / elements 136,945 / flops 6,670 / macros 14 / **undriven 0**）
- **重跑 11:45 起**（`gate/out-opt/`）：检查点 561,319 与 1,062,339 均 **mismatched=0** → 版本对上了
- 轨迹不变：`gate/soc/soc_trace_opt.txt`（E 100,845,160；dc2ccfbd 的 RTL 1000 题端口轨迹）
- 预计 100.8M 事件 ~9–13 h → **深夜出结果（ETA 00:00–01:00）**；跑完写 §C.26 + 交底书 A2 四处 + HANDOFF
