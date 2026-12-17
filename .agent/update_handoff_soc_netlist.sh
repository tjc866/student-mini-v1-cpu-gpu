#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：整芯片基线网表出来了（2026-12-17 23:43，提交见下）

- **`gate/pnr/unit_full.v`**（10.3 MB）：76,402 cells + 18 宏，**面积 15,208,241 µm²，65% 利用率**
  （5200×4600 die）。流程：`full_netlist.tcl`（floorplan→宏摆放→CTS→hold repair→global_route→写网表，
  **跳过了 detailed_route**——detailed_route 太慢：0th iteration 30% 就 50 分钟、150k violations）
- 时序：setup 最差 −20.87 ns（async recovery 路径），hold 最差 −0.0521 ns → **时序不合格**（不影响 A2 门级功能仿真）
- 详细路由日志在 `gate/logs/pnr-full-raw.log`（被杀在 30%），网表流程日志 `pnr-fullnet-raw.log`
- 下一步：**门级 1000 题**（整芯片 gatesim，45.79M 周期 ≈ 9.4 小时）；需要先录 45.79M 周期的端口轨迹
  （DFI rddata 128b + serial）；然后优化后整芯片（`f6e2969…` sim.v 同流程）
EOF
echo ok
