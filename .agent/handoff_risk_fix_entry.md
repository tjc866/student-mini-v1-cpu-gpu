
## 追加：风险项处理（2026-12-19 22:36）

- **B4.1**：报告加 4 张图（`cpu/figures/fig1-4.svg`，一图一论点：CPU 周期/P3、A2 四处、签核 WNS、NanoChat 三时间），
  `cpu/REPORT.md` 的 §0 后加“图表（一图一论点）”节；`.agent/sync_desktop.sh` 同步 figures 到桌面；commit `0972c96`
- **A3.2 CPU 开放问题**（原证据是 C 模型 → 风险）：用 `gate/logs/nano-q/q{0..11}/` 的 12 个手工 image
  在 **CPU NanoChat RTL harness**（`run_student_mini_native_cpu.py`）上逐个跑：
  - 需要 PATH 带 `sources/.venv/bin`（meson/ninja）+ `$HOME/tools/riscv32-gnu-toolchain/bin`（否则 meson/riscv 找不到）
  - **q0（你好朋友呀）已完成**：tokens `23 52 109 4`（= C 参考一致），`complete: true`，console 在
    `sources/build/student-mini/native-cpu/85c43057…/console.log`
  - q1..q11 由 `.agent/cpu_nano_open_questions.py 1` 串行跑（每个 ~18 min → 预计 ~3h）；输出
    `gate/logs/cpu-nano-open-questions.txt`（+ 每题的 `gate/logs/cpu-nano-qN.log`）
- 脚本：`.agent/make_q_manifests.py`（给每个 qN 补 manifest.json）、`.agent/run_cpu_q.sh`、
  `.agent/cpu_nano_open_questions.py`
- **遗留**：A3.5 GPU（整颗 GPU 网表做不了）、GPU“优化前布线后网表”（无 baseline Vortex 网表）、C.1 的 5 分档验证仍是 Python 模型
