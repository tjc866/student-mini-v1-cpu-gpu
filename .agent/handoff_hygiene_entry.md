
## 追加：再对清单检查后的补强（2026-12-20 08:2x）

- **撤掉报告里的自评**：`优化最终报告-技术交底书.md` 里残留一行“**自评合计（仅自己看，报告里不出）**：A ≈ 39.0”，
  以及各处 “→ 各 2 分 / → ×1.00（16 分）” 之类的自评标注 → 全部删掉（自评只在对话里）；交付说明里“逐条、自评”改成“逐条对照”
- **A4.1 环境**：`cpu/REPORT.md` §7 加“本机环境（实测用）”表（Verilator 5.040 / yosys 0.52 / OpenROAD 90e29809 /
  sky130hd tt / venv 3.14 / riscv 工具链 / g++），并写“一键 `bash verify_all.sh` → 6/6 PASS”
- **A1.2 边界覆盖**：§2.2 后加“A1.2 数值范围的边界用例覆盖”：1000 题 scenario 统计——
  `topk` ∈ {1,2,4}（≤4）、`splits` ∈ {1,2,4}（另有 `bad-split` 10 题 splits=3 故意非法）、
  `int8-min/max`、`scale-min/max`、`saturate-min/max`、`scale-zero/negative/nan/±inf`、`bad-length`/`bad-expert`/`bad-hidden`、
  `backpressure`/`response-hold`/`reset-recovery`/`dma-error`；→ 四处 1000/1000
- 脚本：`.agent/clean_tech_summary_scores.py`、`.agent/check_ksplit*.py`
