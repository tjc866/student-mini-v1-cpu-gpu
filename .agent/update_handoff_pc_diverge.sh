#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：CPU 取指卡住 —— 二分定位到 cycle 200（2026-12-18 07:xx）

- RTL 侧加了 debug（`patch_feq_*` 系列）：PC、fetchPc_booted/inc、dataCache 响应、UART wrport、**iBusWishbone_ADR/STB/CYC/ACK/WE**
- 对比结果（每 100 周期采样 PC）：**cycle 200 首次分歧** —— RTL PC=0xcc，gatesim PC=0（gatesim 到 cycle 400 才 0x8，慢半拍）
  - 0~8 周期两边完全一致（pc=0, booted cycle2=1, inc=0）✓
  - **cycle 140-144：RTL 的 iBusWishbone = adr=0, stb=1, cyc=1, ack=0**（CPU 发起第一次取指，地址 0，还没收到应答）
- gatesim 侧：名字映射表（names.txt，--compile 输出）能查任意网；
  - `build_soc_coursesimsoc_ibus_adr[0..31]` 等网在 ✓；`ibus_stb/cyc/ack` **不在**（综合时被合并/改名）→ 用 `VexRiscv.iBusWishbone_ADR/WE` 等
  - VexRiscv 的 `iBusWishbone_ACK/STB/CYC` 在 RTL 模型里存在（`__PVT__iBusWishbone_*`）
- 下一步：查 **ROM 读**（ibus 地址 0 → rom → rom_dat_r → ibus_dat_r → ack）在 gatesim 里回没回来；
  怀疑 ROM 的 memory_map（mux 树）或 ROM 的地址寄存器/init
- 调试工具链（已提交）：
  - `.agent/pc_compare.sh`（RTL/gatesim PC 对比）、`.agent/run_gatesim_dump_named.sh`（按名字 dump 内部网）、
    `.agent/find_pc_ids.py`、`.agent/patch_feq_ibus.py`
  - RTL Verilator 的 sim_init.cpp 里有 RTLDBG 打印（窗口由 `patch_feq_rtldbg3.py` 控制）；改完要 `make -C obj_dir -f Vsim.mk Vsim`
EOF
echo ok
