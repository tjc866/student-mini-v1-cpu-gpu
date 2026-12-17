#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：作者流程的"全景图"（2026-12-17 晚）

`sources/integration/student-mini/release/process-graph-cpu-gpu.json` 给出了作者的生产流程：
- 模块 4「物理实现」: 签核门 / 布图探索 / 结构变体 / **ROM bank ×25 硬化** / **CPU 顶层 ORFS 流程** /
  分割·冻结 / 4 象限分块 / 布线后 ECO / 顶层组装 / 全芯片 STA
- 模块 5「门级活动与功耗」: RTL 端口轨迹 / 门级重放 gatesim / SAIF → report_power / 分层门级重放
- 12 个 SRAM 宏分成两排：TOP_ROW（VexRiscv 的 6 个：IBus banks、IBus tags、RegFile×2、dataCache data_merged、dataCache tags）
  + BOTTOM_ROW（sram.0.0/0.1、data_mem_quad0..3）——见 `prepare_student_mini_cpu_top_physical.py`
- 物理顶层 = `cpu_student_mini_physical_top_asic`（external 端口 + DFI 端口 128/13/2/... 取代 SDRAM 模型）
  —— 见 `student_mini_cpu_replay_sources.py` 的 `wrapper()`
- ROM bank 是 25 个独立硬化块（各自有 physical/cpu/rom-bank-XX/ 的 6_final.*），**内容 = 固件**
  → 要跑我们的 1000 题必须用我们的镜像重做 25 个 ROM bank（作者流程的「ROM bank ×25 硬化」）

**结论**：整芯片 = 复现作者的工业级流水线（25 ROM bank 硬化 + 顶层 ORFS + 分块 + ECO + 组装 + STA），
脚本基本在包里但缺 `grading/evidence/.../staged-openram-banked-manifest.json` 等私有产物、且 70 个脚本硬编码
`/home/soclab` 路径 —— 10 天内不现实。
EOF
echo ok
