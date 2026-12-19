
## 追加：GPU 布线后网表 × 1000 题全部 lane 事务 = 0 失配（2026-12-19 20:51）

- 给 `VX_alu_muldiv.sv` 的 `g_w8a8_lane` 加 `VX_W8A8_DUMP` 仿真 dump（只记 `in_valid_i` 事务的 value/scale）；
  `CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DVX_W8A8_DUMP"` 重编 `sw/runtime/rtlsim` → 跑 `w8a8ops -w` 1000 题
  （`PERF cycles=31,686,899`, `DONE 1000 cases`）→ **每 lane 17,660 笔**，4 lane 共 70,640 笔
  （`gate/logs/gpu_lane_calls_{0..3}.txt`）
- `gate/tb_lane_calls.cpp`（与 tb_lane 同节奏：5 拍复位 + 8 拍 warmup + 每笔等 out_valid）在 lane RTL 回放
  → 每 lane **117,694 拍**轨迹（`gate/logs/gpu_lane_calls_{0..3}.trace`）
- **最终版 GPU 布线后网表** `gate/pnr/unit_gpupipe.v`（w8a8_lane，Setup +2.6283 / Hold +0.3881 / DRC 0 / 天线 0）
  的 gatesim 程序 `gate/unit-program-gpu-eni` 上回放 → 4 lane 各 **cycles=117,694, checked=117,693, mismatched=0**
  （`gate/out-gpu-calls-{0..3}/gatesim.json`，`--check-from 1`）
- 报告：`cpu/REPORT.md` 新增 **§C.27**；A2 系数行（883）与 §C.20 行（1791）加 GPU 记录；
  `优化最终报告-技术交底书.md` 四处测试行 GPU 部分更新
- `verify_all.sh` 仍 **6/6 ALL PASS**（Vortex 文件不在 MANIFEST 范围内）
- 注意：`VX_W8A8_DUMP` 只是仿真 ifdef；正式重编 rtlsim 时不带该宏即可（CONFIGS 变化会触发重建）
