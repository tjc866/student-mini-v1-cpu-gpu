
## 追加：A3.1 GPU 12 个冻结会话 12/12 一致（2026-12-18 23:50）

- 做法：`tests/regression/nano/` 换 `image.bin`(源树 + build 树各一份) + `student_mini_native_image.h`(源树)，
  **touch kernel.cpp / operator_scalar.c / student_mini_native_nano.c 强制重编 kernel**（头文件改了但 Makefile 的
  `VX_HDRS` 为空 → 不 touch 就不重编 → token 会“少头”错）；`cd vortex/build && CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE"
  make -C ./tests/regression/nano run-rtlsim`
- 结果：`gate/logs/gpu-nano-12-compare.txt`：**12/12 逐 token 一致**（与 `nano-final-12.txt` 的冻结 token 对照）；
  每会话日志 `gate/logs/gpu-nano-<hash>.log`；汇总 `gate/logs/gpu-nano-12.txt`
- 脚本：`.agent/gpu_a31_12_sessions.sh`、`.agent/gpu_a31_compare.py`
- **A3.2 GPU**（8 验证题 + 4 词表外题）：手搓 image（改 `user.utf8`+`prompt.tokens.u32` 段与头文件
  #define，`.agent/make_question_image.py`）→ `.agent/gpu_run_image.sh` → 后台在跑（`gate/logs/gpu-nano-open-questions.txt`）
- **A3.5 CPU**：nano SoC（`native-cpu` 构建，含 w8a8）DFI-cut → yosys 95,538 cells + 14 宏 →
  OpenROAD P&R（`gate/pnr/nano14_fast.tcl`，密度 0.25、`-allow_congestion`、**没做 hold 修复/只全局布线**）
  → `gate/pnr/unit_nano.v`（12,075,224 µm²、51% util）+ 宏引脚还原 → `unit_nano_fixed.v`
  → gatesim 程序 `gate/work/program-nano/`（nets 115,345 / elements 106,202 / flops 8,553 / macros 14 / undriven 0）
  → 轨迹 `gate/soc/soc_trace_nano.txt`（E 9490542；tokens 23,52,109,4 会话）→ gatesim 回放跑着（23:35 起，ETA ~01:20）
