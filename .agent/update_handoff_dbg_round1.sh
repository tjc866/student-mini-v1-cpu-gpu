#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：门级 mismatch 调试 第 1 轮（2026-12-18 01:0x）

- 排查记录：
  - `storage`（UART TX FIFO）在 RTLIL 里只有 **1 个读口** —— 正常：第 2 个读口（写口回读 wrport_dat_r）是死逻辑被 `opt` 掉了；
    它走 memory_map（flops），日志 "Mapping memory \storage: 16 $dff / read interface 1 $dff and 15 $mux" 正常。
  - gatesim 侧可以 dump **端口 + 宏引脚**（saifmap 的 `T`/`P` 行，net 编号）：`GS_DUMP_CYCLE=4162 GS_DUMP_NETS=...`
    （`.agent/extract_dump_pins.py` 抽了 data cache 宏的 dout1/addr1 编号 → `gate/soc/dump_pins.txt`）；
    4162 时 data cache 宏引脚全 0。
  - RTL 侧 Verilator 模型内部信号大多被优化掉（`Vsim_sim.h` 里 `uart_tx_fifo_wrport_we` 等没有）→
    要做 RTL 内部对比得重编 Verilator（`--public`/`--no-opt` 或给 RTL 加 debug `$display`）。
  - **重要线索：LiteX 生成的内存注释是 `Mode: Write-First`**（sram/tag_mem/data_mem_grain 都是）；我为了能映射做的
    "数据寄存器" 等价改写让它变成 **Read-First**（同周期同地址读到旧值），而轨迹来自**原始 RTL（write-first）**。
  - 试过给 4 quad + tag_mem + 2 sram 加写直达转发（`data_r <= we ? dat_w : mem[adr]`）：
    **Yosys 反而不认这个内存**（mux 挡在读口前，memory_dff 找不到读寄存器）→ 内存回退 FFs，综合成 109,032 cells + 13 宏
    （原 76,594 + 18 宏）→ **已回退**（git checkout 到 12e438b 状态）。
  - 下一步：a) 正确表达 write-first（可能走 yosys 的 RD_TRANSPARENCY / memory_dff 地址 FF 路线，或 libmap 的 emulation），
    b) 重编 Verilator 带 `--public` 做 RTL 内部对比确认是否真的是内存语义差异。
- 当前提交状态：12e438b（read-first 版本 76,594 cells + 18 宏 + feq 网表 + 轨迹 + gatesim 编译）
EOF
echo ok
