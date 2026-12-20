# -*- coding: utf-8 -*-
# Record the whole-Vortex synthesis feasibility probe (sv2v + yosys, nangate45) as §C.30.
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
p = ROOT + 'cpu/REPORT.md'
s = io.open(p, encoding='utf-8').read()
sec = '''
---

## C.30 整颗 Vortex 综合可行性探测（2026-12-20 13:32）

**为什么做**：A3.5 的 GPU 侧要求"在布线后网表上复现 token"。之前说"Vortex 手写 SystemVerilog 接口，yosys 综合不了"——
这条要更正：Vortex 自带 `hw/syn/yosys`（**sv2v → Yosys → ABC → OpenSTA**），sv2v 本机就有（`~/tools/sv2v`），
流程注释里还跑过 `gfx`（517,914 DFF）的 DUT。

**这次实际跑通的**：

| 步骤 | 结果 |
|---|---|
| `gen_sources.sh -P`（verilator 预处理）| **239 个文件**（`build_Vortex/src`，需加 `-I build/hw` 才能找到生成的 `VX_config.vh`/`VX_types.vh`）|
| `sv2v --top=Vortex` | **project.v 2.8 MB**；239 个源文件 → 单文件 |
| `yosys` 综合+映射（**nangate45** 库，本机没有流程默认的 asap7）| **10 分 33 秒**，`Vortex_mapped.v` 131 MB |
| 网表规模 | **1,098,861 cells（57 种）**、**97,782 个触发器**（95,065 DFF_X1 + 2,717 DFFR_X1）、面积 1,049,508 µm²（nangate45，时序单元占 42.3%）|
| RAM 黑盒 | **5 个**（3× `VX_sp_ram_asic`、2× `VX_dp_ram_asic`；SRAM 估计 47,210 µm²）|
| 隐患 | 5 条 latch 推断警告（sv2v autoblock：scheduler / cache_init）；`RUN_STA=0`（流程没跑 STA）|

**拿这个数字对照**：CPU 整芯片优化后 **129,190 cells**、优化前 76,355 cells → **Vortex 整颗是 CPU 的 8.5×**。

**结论（为什么还是不做整颗 GPU 的"布线后网表"）**：
1. **综合**这一关通了（10 分钟）——所以"综合不了"的说法已更正；
2. **没有 P&R**：Vortex 只有综合 flow（yosys/DC/Vivado），没有 place & route；要"布线后网表"得给 **1.1M cells + 5 个 RAM 宏**自己写 floorplan/SDC/宏 LEF-LIB 再跑 OpenROAD。
   CPU 整芯片（129k cells、14 宏）我们跑了 3 版、每版 1–3 小时；Vortex 规模 8.5×，WSL 只有 7.8 GB 内存，预估多轮失败；
3. 之后还要 **gatesim 回放**：NanoChat 15.6M 周期 / 1000 题 31.7M 周期（CPU 129k cells 回放 109.9M 事件用了 8 小时；1.1M cells 预估再慢一个量级）。

→ 所以 **A3.5 GPU 的"整颗 GPU 网表"仍不做**，但理由从"综合不了"改成"**综合可行，P&R 无流程 + 规模是 CPU 的 8.5×**"，并留证据：
`gate/logs/vortex-whole-syn-stat.txt`、`-sram.txt`、`-syn.log`、`-syn.sdc`；
`hw/syn/yosys/build_Vortex/out/Vortex_mapped.v`（131 MB）。
'''
if 'C.30 整颗 Vortex 综合可行性探测' not in s:
    s = s.rstrip('\n') + '\n' + sec
    io.open(p, 'w', encoding='utf-8').write(s)
    print('C.30 appended')
else:
    print('already there')

p2 = ROOT + '优化最终报告-技术交底书.md'
s2 = io.open(p2, encoding='utf-8').read()
old = 'A3.5 **CPU 已补**（§C.25）、GPU 0/1'
new = ('A3.5 **CPU 已补**（§C.25）、GPU 0/1；GPU 整颗网表**综合已试通**（sv2v+yosys，10 分钟，'
       '**1.1M cells / 97.8k flops**，是 CPU 整芯片的 8.5×；但没有 P&R 流程 → 布线后网表不做，§C.30）')
if old in s2:
    s2 = s2.replace(old, new)
    io.open(p2, 'w', encoding='utf-8').write(s2)
    print('交底书 updated')
else:
    print('交底书 key not found')
