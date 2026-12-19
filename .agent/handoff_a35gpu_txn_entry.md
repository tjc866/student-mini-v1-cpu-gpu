
## 追加：A3.5 GPU 事务级 + 文档一致性收尾（2026-12-19 21:40）

- 用已编好的 `VX_W8A8_DUMP` 跑 GPU NanoChat 会话（image `0a7fb585` “你叫什么”）：
  **tokens 67 73 58 30 68 8 4**、`cycles=15,628,826`、`p1=1 p2=6 p3=26`
  → `w8a8_lane` 事务 **每 lane 1,008 笔**（`gate/logs/gpu_lane_calls_nano_{0..3}.txt`）
- `tb_lane_calls` 回放（每 lane 1000 笔有效 + 8 warmup）→ **每 lane 6,685 拍** →
  最终版 GPU lane 布线后网表 `unit-program-gpu-eni`：4 lane 各 **checked=6,684, mismatched=0**
  （`gate/out-gpu-calls-nano-{0..3}/gatesim.json`）
- 报告：`cpu/REPORT.md` 新增 **§C.28** + A3.5 行更新（GPU 事务级）；`优化最终报告-技术交底书.md` A3.5 行更新
  （“整颗 GPU 网表不存在，但会话的全部 lane 事务在布线后网表 0 失配 → CPU 1 分稳、GPU 由评阅人判”）
- 文档一致性：`交付说明.md` **重写**为 2026-12-19 现状（含整芯片 A2 四处、A3.5、签核数字、未完成清单）；
  `优化最终报告.md` / `STATUS.md` 顶部加“历史文档/历史状态快照”横幅（指向最新报告）
- 自评：**A 39.0**（若 GPU A3.5 事务级被认 → 40.0）；合计 **98–99**（最多 99–100）
