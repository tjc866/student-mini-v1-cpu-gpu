#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：整芯片门级 1000 题 — 轨迹录好、编译通过、但回放 mismatch（2026-12-18 02:1x）

### 关键更正：1000 题基线是 fe398d1a，不是 first-case-ok
- `first-case-ok` 的 ROM 是 10422 字的"第一个用例"固件；**1000 题基线 = `fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c`
  （ROM 10440 字；`cpu/step_run1000.sh` 里 `BASE=...fe398d1a`，有 console.log + 已编好的 Vsim）**
- 重做了：`.agent/cut_dfi_feq.py`（切 DFI）→ 四个内存变换脚本（顺序：sram_sync_read → mem_sync_read_all → sram_split → grain_merge_quads）
  → **综合必须在 feq 的 gateware 目录里跑**（`$readmemh("sim_rom.init")` 读 cwd！之前 cwd 在 first-case-ok → ROM 固件错）
  → 综合结果 76,594 cells + 18 宏（`gate/soc/soc_baseline_synth.v`）
- P&R：`full_netlist.tcl`（~30 分钟）→ `unit_full.v` → `.agent/fix_macro_pin_nc.py`（修 90 个宏引脚 + one_/zero_）→ `unit_full_fixed.v`
  → `compile_soc2.sh` 编译 gatesim 程序 `gate/work/program-soc2/`（nets 92,968 / elements 85,510 / flops 6,736 / macros 18 / **undriven 0**）

### 轨迹录制（feq 的 Verilator）—— 重要机制
- `sim_init.cpp` 的 `litex_sim_dump()` 补丁（`.agent/patch_feq_trace.py`）：直接读内部信号
  `s->__PVT__build_soc_coursesimsoc_new_banks_read_data3`（128b）和 `..._new_banks_read3`（1b）
  + 顶层 `r->serial_*` / `sim_trace`，写 `soc_trace.txt`（gatesim 格式，`L C/I/O` 头 + `I c hex`/`O c hex` 只在变化时）
- **时序约定**：gatesim 的周期 k = 时钟低相位施加 I k、**在上升沿之前**比较 O k → 记录必须在 **clk=0 的 dump**
  （`if (clk != 0) return;`），cycle = 已见上升沿数
- 轨迹：`gate/soc/soc_trace.txt`（9.7 MB，75,174 条 I，422,036 条 O，最后一个变化在 cycle 109,998,623）
  - 注意：sim 每周期 2 tick（timebase 500000ps，clocker 1MHz），要按上升沿数；sim 会一直跑要到 timeout（不会自己停）
  - 1000 题跑完（console 到 ordinal 999）约 2 分钟；轨迹到 110M 沿（≈110M 周期）
  - `gatesim` 需要轨迹末尾有 `E <cycle+1>` 行，否则 "stimulus has no end record"

### 卡住的地方：20k 周期回放 15,839 mismatch
- 试跑 `gate/out-soc20k/`（P&R 网表）和 `gate/out-soc20k-synth/`（综合网表）：**同样的 15,839**，
  first_mismatch_cycle=4162，first_mismatch_bits="4 6 8"（= serial_source_data 的 bits），宏观控制位（valid/ready/sim_trace）**对**
  → 设计在跑、时序对（4162 周期后串口才开始出数据）、只是**串口数据 = 0**（RTL 期望 0x0a）
- 已排除：P&R/宏引脚还原（综合网表一样错）、ROM 固件（修 cwd 后仍一样）、宏 read-first/write-first 顺序（改 gatesim 重编无变化，已 revert）
- 观察：`macro_read_write_conflicts: 1472`（每 20k 周期）；错的是**数据通路**（UART FIFO 的 storage 16×10 这条链），
  控制位都对 → 嫌疑：memory_dff 吸收读寄存器、memory_map（storage FIFO 2 读口？日志只看到 `storage'[0]`）、
  memory_share、VexRiscv 数据 cache/cs 宏的读写语义
- 下一步调试：用 `GS_DUMP_CYCLE=4162 GS_DUMP_NETS=...`（saifmap.txt 有 net 名→编号）对比 gatesim 内部值；
  或录 RTL 的前 5k 周期 VCD（tracer）对比内部信号；重点看 `storage`（UART TX FIFO）和 CPU 写数据通路
EOF
echo ok
