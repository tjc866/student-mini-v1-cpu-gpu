#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：整芯片综合成功（2026-12-17 晚 4，提交 6491abe）

- **sram 拆 2×1024×32**（地址[10]选半）→ 2 个 `sram/sram_1`，`memory_share -nosat` 合 4 个字节写口
  → **26 个宏**（7 VexRiscv cache/tag + 16 grain + tag_mem + sram×2）
- 剩 10 个内存（rom 10422×32、regfile、mem、storage*）→ `memory_map`（ROM → 16,692 `$mux` mux 树）
- `techmap` → `dfflibmap` → `abc -liberty` → **sky130 网表 77,095 cells / 10.9 MB**
  （`gate/soc/soc_baseline_synth.v`；脚本 `.agent/soc_full_synth.sh` + `gate/soc/memmap_cut.ys`）
- 注意：ABC 前必须先 `techmap`（否则 "Extracted 0 gates"）

### 下一步（还没做）
1. **P&R**：OpenROAD — floorplan 用包里的 DIE 5200×4600 / CORE 20..5180, 20..4580, density 0.30；
   SDC `sources/integration/student-mini/cpu_constraint.sdc`（clk_i→sys_clk）；
   **26 个宏的摆放**要自己定（作者的 12 宏两排布局不再适用）；
   ~77k cell P&R（估 2-4 小时）
2. **时序**：10 ns；基线余量只有 +0.06 ns，加了 w8a8_mmio 可能不收敛（要先看 STA）
3. **门级 1000 题**：gatesim（~9.4h 一次）；轨迹录制
4. **A2 还要"优化后整芯片网表"**（同样的流程，用 `f6e2969.../soc/gateware/sim.v`）
EOF
echo ok
