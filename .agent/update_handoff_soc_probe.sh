#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

---

# 2026-12-17 晚: 整芯片（SoC）方向 — 探路结论

## 目标
A2 系数 ×0.85 → ×1.0（缺"优化前整芯片布线后网表 × 1000 题"）+ A3.5 CPU（Nano 在布线后网表）

## 已探明的
- **基线 SoC RTL**: `sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v`（0 处 w8a8）；
  优化后: `.../cpu/f6e2969.../soc/gateware/sim.v`（33 处 w8a8）
- **Yosys 能读/层次化**该 RTL（`sim` 顶层；VexRiscv + 共享 RTL + sim.v）
- **直接 synth -flatten 会 OOM**（WSL 7.8 GB）：内存阵列被展开成 flop（I/D cache、regfile、
  data_mem_grain0..15 16×512×8、storage*、rom、sram、mem_1..4 4M×128 SDRAM 行为模型…）
- **作者的内存映射在包里**（`sources/integration/student-mini/`）：
  - `cpu_sram_library.txt`（memory_libmap 库：`$__STUDENT_CPU_SRAM32X1024_`，abits10 width32 byte8，
    共享时钟 "C"，读口 rden，init none，**无 wrtrans**（同址读写不确定））
  - `cpu_sram_map.sv`（techmap → `student_mini_cpu_sram_32x1024`）
  - `cpu_sram_32x1024.sv`（原语声明）
- **作者的整套物理流程脚本在 `sources/scripts/`**（200+ 个 Python，70 个硬编码 `/home/soclab/...`）
  - 入口例如 `run_student_mini_cpu_synthesis.py`（--replay …）、`prepare_student_mini_cpu_top_physical.py`、
    `prepare_student_mini_cpu_reset_boundary.py`、`prepare_student_mini_cpu_storage.py`、
    `map_student_mini_cpu_storage.py`、`prepare_student_mini_cpu_macro_merge.py`、`run_student_mini_platform_physical.py`
  - **但是**：引用 `grading/evidence/vortex-physical/staged-openram-banked-manifest.json` —
    该目录/文件**不在包里**（`sources/grading/` 只有 rubric/spec/page-evidence；没有这个 manifest）
  - 每个阶段是"门禁"：检查 SHA 绑定、上一阶段 completion.json
- 内存形状（sim 顶层）：rom 10422×32、sram 2048×32、mem 17×8、storage 16×10 ×2、
  mem_1..4 4194304×128（SDRAM）、storage_2..5 8×25、tag_mem 512×22、
  storage_6 3×130、storage_7 3×38、data_mem_grain0..15 16×(512×8)
  + VexRiscv 的 7 个 cache/storage（作者流程 `len(cache_names)==7` 也是 7 ✓）

## 结论 / 下一步选项
1. **作者流程不能直接跑**（缺 grading manifest + 路径硬编码）
2. **自己综合**：可用作者的 `cpu_sram_library.txt` + `cpu_sram_map.sv`；但要先处理内存形状
   （tags 128×22 / 4×1024×8 / 16×512×8 / regfile 32×32 / SDRAM 行为模型）——
   SDRAM 模型在 physical top 里应被切掉（DFI 端口外接）；作者有 reset-boundary/cut 脚本
3. 预期收益：A2 系数 +2.4（要"四处都测完"，需基线整芯片网表 ×1000 题）；
   A3.5 CPU +1（同网表 + Nano）；GPU 半边 10 天不现实

## 时间/风险
- 整芯片 P&R（~57k cell）+ 时序（基线余量 +0.0648 ns）+ 门级 1000 题（~9.4h 一次）
- 10 天内勉强够；但今天到此为止（WSL 长时间重负载，别同时跑太多）
EOF
echo ok
