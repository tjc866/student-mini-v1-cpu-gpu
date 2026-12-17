#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：iBus=dBus 的 assign 是**正确的**（LiteX 共享读数据总线）；slave_sel/地址都对（2026-12-18 04:2x）

- **更正上一轮疑点**：网表里的 `assign iBusWishbone_DAT_MISO_regNext = dBusWishbone_DAT_MISO_regNext` **不是 bug**——
  RTL 里 LiteX 把 `ibus_dat_r` 和 `dbus_dat_r` 都接 `builder_shared_dat_r`（共享读数据总线），两个 regNext 输入相同，
  综合把它们合并（加 assign）是**正确**的
- 沿链往下查，gatesim 的都对：
  - `builder_slave_sel_r = 01`（ROM 被选中 ✓，bit0=ROM）
  - `builder_shared_adr = 3,4,5`（取指地址 ✓）
  - ROM 输出 `coursesimsoc_dat_r = 0x13`（140 周期）✓
- 但 CPU 的 `DAT_MISO_regNext` = 0（RTL = 0x13）→ 断点在 **`builder_shared_dat_r`（共享读数据寄存器，RTL 里是 reg/mux）**
  - gatesim 的 names 里 `builder_shared_dat_r` 出现 0 次（它被综合折叠了）；`builder_slave_sel_r` 有（`builder_slave_sel_r[0..5]`）
  - RTL: `builder_shared_dat_r <= mux(builder_slave_sel_r, {coursesimsoc_ram_bus_dat_r, ...})`（line 2103-2106）
- 下一步：`builder_shared_dat_r` 的 mux/寄存 在综合网表里被折叠成什么（找它的 G 网），以及 gatesim 对 `reg = mux(...)` 的编译
  （特别注意 RTL 里 2104 行是多行 mux + 2103 的 `<= 0` + 2106 的 `<= 32'd4294967295` 的多分支赋值——可能是 gatesim 编译器的多驱动/默认值处理问题）
- 工具：`.agent/sel_compare.sh`、`.agent/probe_regnext_net.sh`
EOF
echo ok
