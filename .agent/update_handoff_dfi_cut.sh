#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：DFI 边界切割成功（2026-12-17 晚 2）

- 照作者 `export_student_mini_cpu_boundary.py` 的 `cut_dfi_inputs`，对基线 sim.v 切了 DFI 返回：
  - `sim_baseline_cut.v`（`gate/soc/`）；`sim` 顶层多了 `build_soc_coursesimsoc_dfi_p0_rddata[127:0]`、
    `..._rddata_valid` 两个输入端口，去掉 `new_banks_read3` 驱动的 assign。
  - Yosys 读入必须 **cwd = gateware 目录**（`sim.v` 里有 `` `include "sim_rom.init" ``）。
- 切完之后 `mem_1..4`（4M×128 SDRAM 行为模型）**被剪掉**（dead logic）→ 剩 **35 个内存**。
- 作者 `prepare_student_mini_cpu_macro_merge.py` 的规则（要照做）：
  - 16 个 `data_mem_grain*` 每 4 个并 1 个字节掩码 32×1024 宏（→ 4 quad）
  - 4 个 `dataCache_1.ways_0_data_symbol*` 并 1 个（data_merged）
  - 2 个 16×10 UART FIFO 改 RTL 寄存器数组
  - 其余：tags 128×22、tag_mem 512×22、sram 2048×32、rom 10422×32（→ 25 ROM bank 硬化）、regfile 32×32（异步读）
- 作者总流程：**(storage) 29 个 `student_mini_cpu_sram_32x1024` → macro_merge → 12 宏**。
- 下一步：自己的多宽度 `memory_libmap`（8/22/32 宽 → 1024×32 宏）+ 合并 → 综合试验。
EOF
echo ok
