#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：CPU 第一次取指卡住 —— iBus 读数据是 0（2026-12-18 04:1x）

- **关键对比**：RTL 的 `iBusWishbone_DAT_MISO_regNext` = **0x00000013**（140-143；ROM 第 2 字 ✓），
  **gatesim 的一直是 0** → CPU 拿不到取回的指令数据 → 第一次取指失败 → PC 卡在 0
- gatesim 里 `ibus_dat_r` **在网表里不存在**（被综合折叠）；`VexRiscv.iBusWishbone_DAT_MISO` 也一样（只有 `..._regNext` 的 32 位有名字）
- 综合网表里 `VexRiscv.iBusWishbone_ACK/STB/CYC` 也**都没有**（被折叠/改名）→ 没法按名字 dump，只能靠 `DAT_MISO_regNext` 或数据流倒推
- ROM 侧数据是对的：gatesim `coursesimsoc_dat_r` = 0x13（140）✓、`0x0b00006f`（100-135）✓
- 也就是说：**ROM → ibus 总线 → CPU 的 DAT_MISO → regNext** 这条链在 gatesim 里断了（还是综合/网表问题）
- 下一步：在 gatesim 的 names.txt 里找 `DAT_MISO` 的前后driver（或者用 `VexRiscv._zz_...` 反查），
  确认是合成把 `ibus_dat_r` 连错、还是 gatesim 编译器的连接/位宽处理有问题
- 工具：`.agent/miso_compare2.sh`、`.agent/patch_feq_miso.py`、`.agent/probe_ibus_datr.sh`
EOF
echo ok
