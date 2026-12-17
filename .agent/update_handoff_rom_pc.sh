#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：gatesim 的 ROM 读正常；PC 对比可能有信号名对不上（2026-12-18 02:0x）

- gatesim 的 ROM 读**正常**：`coursesimsoc_adr=0` 时 `coursesimsoc_dat_r=0x0b00006f`（sim_rom.init 第 1 字 ✓）；
  cycle 140 起 adr 变 3/5 等（取指在动）✓
- **警报**：上一轮的 "PC 在 cycle 200 分歧" 可能**是比错了信号**：
  - RTL 侧打印的是 `__PVT__IBusCachedPlugin_fetchPc_pc`（VexRiscv 的 pc = 取指地址）
  - gatesim 侧取的是名字 `VexRiscv.IBusCachedPlugin_fetchPc_pcReg  [N]`（pcReg）—— RTL 模型里**没有** `pcReg` 这个成员
    （只有 `fetchPc_pc` 和 `fetchPc_pcRegPropagate`）→ 两个信号不是一回事
  - 下一轮要按**同名信号**重新对比：gatesim 的 `VexRiscv.IBusCachedPlugin_fetchPc_pc`（net 987，看起来是单个网）或
    `VexRiscv.iBusWishbone_ADR`（和 RTL 的 `iBusWishbone_ADR` 同名）
- 另外：RTL 的 `iBusWishbone` 在 140-210 没有 ack=1（所以 ack 是别的周期/脉冲，140..210 只是观察窗口）
- 工具：`.agent/rom_compare.sh`（ROM 读对比）、`.agent/probe_ack.sh`、`.agent/probe_rom*.sh`
EOF
echo ok
