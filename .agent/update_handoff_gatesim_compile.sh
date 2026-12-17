#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：整芯片 gatesim 程序编译成功（2026-12-18 01:3x，提交 b4b2031）

- 发现 `unit_full.v`（OpenROAD 写出的网表）**18 个宏的 bus 输入（addr0/addr1/din0/wmask0）被写成 `_NC*` 悬空**，
  单 bit 的 csb/clk 正常；常量 `one_/zero_` 也没有 assign → 网表不完整。
- 修：`.agent/fix_macro_pin_nc.py`（从综合网表 `soc_baseline_synth_clean.v` 还原 90 个宏引脚连接；
  转义名 `\name ` 尾部空格要保留，strip 会坏）+ 补 `assign one_=1'h1; assign zero_=1'h0;` → `gate/pnr/unit_full_fixed.v`
- 编译：`gate/work/program-soc2/`（summary: nets 92964 / elements 85506 / flops 6736 / macros 18 / **undriven 0**）
- 下一步：**录 45.79M 周期端口轨迹**（Verilator RTL 仿真，记录 DFI rddata 128b+valid、serial 输入、输出），
  然后 `gate/work/gatesim program.txt saifmap.txt trace out`（≈9.4 小时）；再更新报告。
EOF
echo ok
