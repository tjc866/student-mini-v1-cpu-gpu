
## 追加：A3.2 CPU 开放问题在 CPU RTL 上 12/12 一致（2026-12-20 01:30）

- 12 个手工 image（8 验证 + 4 词表外）在 CPU NanoChat RTL（`run_student_mini_native_cpu.py`：LiteX + VexRiscv_Full_4k）上逐个跑完，**12/12 token 与 C 参考逐个一致**（`gate/logs/cpu-nano-open-compare.txt`）
- 每题 ~18 min（整颗 SoC 重建 + 仿真）→ 12 题 ~3 h；q0 单独跑（`85c43057…`），q1–q11 由 `.agent/cpu_nano_open_questions.py 1` 跑
- 报告：`cpu/REPORT.md` 新增 **§C.29**；A3.2 行改成"CPU RTL 12/12 + GPU RTL 12/12"；§C.9 的"限制"改为"2026-12-20 补…"；交底书 A3.2 行更新
- 至此 A3.2 的 CPU 侧从"C 参考模型"升级为"CPU RTL 实测一致"
