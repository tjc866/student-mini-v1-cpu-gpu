#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：feq2 P&R 撞到全局布线拥塞（2026-12-18 00:54）

- 正确 ROM 的 76,594 cells + 18 宏跑 `full_netlist.tcl` → **00:54 `GRT-0116 Global routing finished with congestion`**
  （`gate/logs/pnr-fullnet-feq2.log`；之前 76,402 那版能过，这版 ROM 大了一点 + 变换后布局更挤）
- 处理办法（下一轮）：`global_route` 放宽容忍（`-congestion_iterations` / `-allow_congestion`），或调 placement density、
  或 global_route 之后直接跳过/继续 detailed_route（`-droute_end_iter` 小）并写出网表；`full_netlist.tcl` 第 48 行是 `global_route`
- 注意：当前 git 里的 `unit_full*.v` 还是 **feq1（76,402 错 ROM）**那版的 P&R 结果（feq2 失败没覆盖）
EOF
echo ok
