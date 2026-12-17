#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：整芯片 P&R 进行中（2026-12-17 晚 5，23:10）

- 综合网表：`gate/soc/soc_baseline_synth_clean.v`（stripped always(assert)），76,402 cells + 18 宏
  （grain 16→4 quad 后：7 VexRiscv + 8 quad + 2 sram + tag_mem）
- P&R：`gate/pnr/full_route.tcl`（die 5200x4600, core 20..5180/20..4580, 18 宏 3排x6列,
  宏原点在作者格点相位 x≡60.25 y≡78.76 mod 15.64；SDC = sources/integration/student-mini/cpu_constraint.sdc）
- 修过的坑（都提交了）：
  1. 网表里 Yosys 的 `always @(...) assert/$write` 块 → 删掉（`.agent/strip_soc_always.py`）
  2. `one_`/`zero_` 常量网 POWER → setSigType SIGNAL
  3. 宏 LEF pin 形状 offgrid / 不是 5dbu 制造网格的倍数 → `gate/models/vortex_sp_32x1024_w4_grid.lef`
     （pin 加宽到 pitch + snap 到 0.005 → `.agent/fix_macro_lef_grid.py`）
  4. 宏摆放要对齐作者的相位格点 → `.agent/snap_macro_placements.py`
- 现在：**detailed_route 在跑**（`gate/logs/pnr-full-raw.log`），0th optimization iteration，
  30% 时 150,572 violations（49 分钟）→ 很慢，可能要几个小时；内存 4.9GB。
- 后续：等它写出 `gate/pnr/unit_full.v` + timing_full_*.rpt + drc_full.rpt → 然后门级 1000 题（gatesim ~9.4h）
  → 然后优化后整芯片（`sources/build/student-mini/cpu/f6e2969.../soc/gateware/sim.v`，同样流程）
- 注意：hold WNS 在 repair 前是 −4.4 ns（945 endpoints）→ 时序大概率不合格，但 A2 只需要"布线后网表上算对"，不要求时序；
  D.2 的签核（单元级）已经完成，不依赖这个。
EOF
echo ok
