#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：断点缩到 DAT_MISO_regNext 这个 flop（2026-12-18 04:3x）

- **更正**：网表 `builder_shared_dat_r` 不是 flop —— RTL 里它是 `always @(*)` + `<=`（LiteX 的组合写法，**不是**寄存器）
- 沿链继续查，gatesim 里都对：
  - `rom_dat0 = 0x13` ✓、`coursesimsoc_ram_bus_dat_r = 0x13` ✓（网表 `assign ... = rom_dat0` 存在）
  - `builder_slave_sel_r = 01`（ROM）✓、`builder_shared_adr = 3,4,5` ✓
- 网表：`dBusWishbone_DAT_MISO_regNext[0]` 的 flop D = `_002129_`，驱动是 **nand4**（输入 `_008538_ _005810_ _008539_ _008542_`）
- gatesim 在 140 周期：`_002129_ = 1`、`_008538_ = 0`、其余 3 个 = 1（nand4 输出 1 ✓ 与 D 一致）
  **但 regNext 的 Q 一直是 0** → 问题在 **这个 flop 的捕获**（D=1 却没有进 Q）
- 下一步：查 `dfxtp_1` 这个 flop 在 gatesim 里的编译（F 行 / IQ / 时钟 / ns 函数），以及 `_002129_` 在 140 之后
  是不是又变回 0（可能是 D 在下一个时刻变了）；对比 RTL 同一 flop 的 D/Q
- 注意：`iBusWishbone_DAT_MISO_regNext` 是 `assign ... = dBusWishbone_...`（RTL 的共享总线），是正常的
- 工具：`.agent/ram_compare.sh`、`.agent/probe_regnextD.sh`、`.agent/probe_002129.sh`、`.agent/nand_compare.sh`
EOF
echo ok
