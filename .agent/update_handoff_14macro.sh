#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：14 宏综合成功 + 14 宏 P&R 启动（2026-12-18 02:03）

- 重新合并 grain→quad（`grain_merge_litex_style.py`）后综合：**76,355 cells + 14 宏** ✓
  （4 个 `data_mem_quadN.0.0.u_macro` 都映射上了；7 VexRiscv + sram.0.0/sram.0.1 + tag_mem）
- 注意：`grain_merge_litex_style.py` 必须在 `cut_dfi_feq.py` 之后、综合之前跑（之前被 cut 重新生成覆盖过）
- 新 P&R 脚本 `gate/pnr/full_netlist14.tcl`（14 宏放在 3x6 网格的 14 个槽，
  `global_route -congestion_iterations 100 -verbose` 防 GRT-0116）→ **已启动**（`gate/logs/pnr-fullnet14.log`，02:02）
- 全量 110M gatesim 仍在跑（01:42 启动，`gate/logs/gatesim-full.log`）
- 下一步：等 P&R 完 → fix_macro_pin_nc（宏引脚还原脚本要按新网表的本征名跑）→ gatesim 编译 → 20k 验证 → 全量
EOF
echo ok
