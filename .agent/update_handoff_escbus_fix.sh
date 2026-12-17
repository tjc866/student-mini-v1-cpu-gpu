#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：gatesim 编译器的转义总线 bug 修复 + 同名信号 PC 对比（2026-12-18 03:1x）

- 发现 **student_mini_gatesim.py 的 `bits()` 转义分支 bug**：`if expr.startswith('\\'): return [strip_name(expr)]`
  —— 没有查 `self.buses`，所以所有用**转义名**连接的 VexRiscv 总线（`wire [31:0] \VexRiscv.IBusCachedPlugin_fetchPc_pc` 等）
  都被当成 **1 位网**（`names.txt` 里只有 1 个 "VexRiscv.IBusCachedPlugin_fetchPc_pc"，没有 [0..31] 位）
- 修：转义分支先 strip 再查 buses → `lsb_first` 展开。**代码已改**（sources/scripts/student_mini_gatesim.py）
  - 重编后 nets 97,649 → **105,508**、elements 89,821 → 96,330、undriven 349 → **1700**（展开后暴露的未驱动位）
  - **但 20k 回放仍是 15,839 mismatch**（串口数据仍=0）→ 还有别的问题
- 同名信号 PC 对比（RTL `fetchPc_pc` ↔ gatesim `VexRiscv.IBusCachedPlugin_fetchPc_pc[0..31]`，只有 13 个位存在）：
  **cycle 152 首次分歧**：RTL pc=0x4（第一次取指），gatesim pc=0 → gatesim 的 CPU 从第一次取指起就卡住
  （上一轮用 pcReg 对比得出 cycle 200 是错的，已更正）
- ROM 读在 gatesim 正常（`coursesimsoc_dat_r` = 0x0b00006f）、reset 正常（int_rst 1→0）、booted cycle2=1
- 下一步：CPU 取指卡在第一次 fetch（pc=0 → ibus 请求 → cache miss → refill → ROM → ack 不回来？）；
  注意 gatesim 名字表里 **没有 ibus_ack/ibus_stb/ibus_cyc**（综合时被折叠/改名），要用别的可观测信号定位
- 工具：`.agent/pc_compare2.sh`（同名 PC 对比）、`.agent/probe_samename.sh`、`.agent/check_summary2.sh`
EOF
echo ok
