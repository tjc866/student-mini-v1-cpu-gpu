#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：找到根因 —— 寄存器初值丢失（2026-12-18 04:xx）

- **根因**：RTL 里 `reg build_soc_coursesimsoc_int_rst = 1'd1;`（上电初值 1，1 个周期后拉低）——综合后**网表里 init 全丢**
  （`grep "init =" netlist` = 0），gatesim 把所有 flop 初始化为 0 → `int_rst` 从 cycle 0 就是 0 → **VexRiscv 从未被复位 → PC=0 → CPU 不跑**
  （验证：gatesim 的 `VexRiscv.reset`=0、PC=0；RTL PC=0x6934）
- 修法（已做）：
  1. `.agent/soc_full_synth_orig.sh` 里加 `tee -o gate/soc/init.txt dump a:init`（192 个有 init 的 wire，**6 个非零**：int_rst=1、
     sdram_storage=0001、sdram_timer_count1=1100001101、rdata/wdata_chunk=0001、builder_count=11110100001001000000）
  2. `.agent/parse_init.py` → `gate/soc/init_list.txt`（"wire width bits" 格式）
  3. gatesim 编译器：`--init-list` 选项 → 程序里写 `S <iq 网 id>`（**注意**：init 在 Q 网，gatesim 状态在 `$gatesim$iq$N` 内部网 →
     用 `q_to_iq` 映射把 S 行指到 iq 网，否则会被初始 settle 覆盖）
  4. gatesim.cpp：读 `S <net>` 行 → `val[n]=1`（在 `val.assign` 之后、初始 settle 之前）
- **现在**：`int_rst` cycle 0=1 → cycle 1=0 ✓、`VexRiscv.reset` 同样 ✓ —— 复位对了；
  **但 PC 还是 0（4158 周期）** → CPU 取指被卡住（IBus cache → ROM 路径没应答），下一步查这条
- 另外：综合时 `write_verilog -siminit` 对门级网表**无效**（flop 已是库单元）；用 `dump a:init` 才是对的
- 已提交：编译器/gatesim 的 init 支持 + init_list（见下一 commit）
EOF
echo ok
