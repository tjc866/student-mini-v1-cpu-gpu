#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'


---

# 2026-12-17: GPU D.2 完成 + C 部分润色（HEAD c80ec9a）

## GPU D.2（w8a8_lane）完成

| 项 | 结果 |
|---|---|
| 流水化 | q511 9 拍 / q22 19 拍，对齐 19 拍；LATENCY 参数保留 19 |
| 集成（A 方案）| w8a8 走 mul 流水（按序）；`LATENCY_IMUL=19`；`is_w8a8_d`（19 拍延迟）末端选 lane 结果 |
| 与 mul 流水同拍停 | pipe 加 `en_i`：GPU lane 接 `mul_ready_in`；vortex 副本带 en_i；
| **共享 pipe/CPU** | 共享 pipe 与 `w8a8_mmio` 已还原为无 en_i（CPU 网表 = 已签核版，勿动） |
| P&R 签核 | Setup **+0.3678** / Hold **+0.0061** / DRC 0 / 面积 153,968 µm² |
| 门级回放 | 684 拍 0 失配（`gate/out-gpu-eni/gatesim.json`）|
| GPU 1000 题（`-w`）| **1000/1000**（之前 999/1000 是反压失步；en_i 修复）|
| GPU 1000 题（`-S`）| 1000/1000（无 en_i 时也 1000/1000）|

**坑**：`gpu/step_ops1000.sh` 走 blackbox 默认 grid=4 block=4 → warp 发散（已知 106 错值）；
正确：`./w8a8ops -w -f inputs.bin -o result.txt` 然后 `python3 gpu/tools/compare_ops.py result.txt`。
之前“第 11 题起不符”全是这个配置问题。

**vortex 修改**（`sources/third_party/src/vortex` 是独立 git 仓库，已提交 `0a026e2`）：
VX_alu_muldiv.sv、w8a8_lane.sv、pipe 副本（en_i）、VX_platform.vh（LATENCY_IMUL=19）。

**P&R tcl**：`gate/pnr/gpu_pipe_route.tcl`（已加 `repair_design` + `repair_timing -setup`）。
en_i 高扇出：不加 repair_design 时 Setup −21.46，加了之后 +0.3678。

## C 部分

- 报告新增 **§C.23 C 部分润色版**（按六档标准：3 分档内容 + 5 分档预测/验证/适用范围，含六档自查表）

## 其他

- `verify_all.sh` 6/6 ALL PASS（2026-12-17 复跑）
- 自评：A 35.6 + B 20 + C 19–20 + D 20 ≈ **94–95**
- 仍缺：A2 系数（优化前/后整芯片布线后网表 × 1000 题）、A3.5（Nano 在布线后网表上复现）——都卡在整芯片（缺作者 ORFS 流程 + 真实 SRAM 宏 LIB）

## 恢复备份指引

- 误删 vortex 文件：`git -C sources/third_party/src/vortex log`（1579c10 / 0a026e2 有 A 方案 + en_i 版本）
- GPU 签核网表：`gate/pnr/unit_gpupipe.v`（+0.3678 版）
- CPU 签核网表：`gate/pnr/unit_pipe5i.v`（+0.9357 版，对应共享 pipe 无 en_i 的 RTL）
EOF
echo "HANDOFF updated"
