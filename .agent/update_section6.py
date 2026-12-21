"""更新报告 §6.1：把门级的真实根因写准确。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

old_start = t.find("### 6.1 门级：网表编译通过，卡在轨迹录制")
old_end = t.find("### 6.2 物理：宏视图缺一半，自写了一半")
assert old_start > 0 and old_end > old_start

new = """### 6.1 门级：工具链能跑，但缺"把我们的 RTL 变成网表"的工具

门级的每一步我们都推到了能跑的程度，结论是**缺的不是方法，是工具链**。

**已经做到的：**

| 步骤 | 结果 |
|---|---|
| 布线后网表 → gatesim 程序 | ✅ `nets=146,943`、`elements=128,612`、`flops=17,804`、`macros=12`、**悬空网络 0** |
| 25 个 ROM bank 作为硬块并入 | ✅ 全部解析 |
| 12 个 SRAM 宏行为模型 | ✅ 自写（read-first 语义） |
| gatesim 引擎速度 | ✅ 实测 **1,358 周期/秒** |
| 逐周期导出 RTL 顶层端口 | ✅ 见下 |

**关键突破：绕开 VCD 录制。**

LiteX 的 `litex_sim_tracer_dump()` 在整个框架里**从未被调用**，`sim.c` 每周期调的是
`sim_init.cpp` 里一个空函数。我们把这个空函数改成直接读 Verilator 模型的内部信号
（`rootp->sim->__PVT__build_soc_coursesimsoc_sdram_*`），成功做到每周期导出全部顶层端口值。

**然后发现了真正的问题。** 检查 `physical/cpu/top/6_final.v.gz` 的网表结构：

```verilog
sky130_fd_sc_hd__conb_1 _66170__73 (.HI(build_soc_coursesimsoc_dfi_p0_act_n));
sky130_fd_sc_hd__clkdlybuf4s50_1 output232 (.A(net231),
    .X(build_soc_coursesimsoc_dfi_p0_cs_n));
```

- `act_n` 被绑成**常量 1**
- `cs_n` 来自**时钟延迟缓冲链**

也就是说，这个网表的 DFI 输出端口**不承载功能信号**，无法用于等价性比对。
改用串口输出比对后仍有约 45% 失配，原因是
**包内网表的 ROM 烧的是交付时的 BIOS，而我们 RTL 仿真跑的是自己生成的测试镜像**——
两者固件不同，输出本就不该一致。

**所以结论是：**

| 需求 | 状态 |
|---|---|
| 基线门级 | 网表能跑，但固件版本与我们的镜像不一致 |
| **候选门级**（我们改过的设计） | **必须重新综合 + 布局布线** |
| 布局布线工具 | OpenROAD 编译卡在 `spdlog`/`fmt` 的 ABI 冲突（见 6.2） |

**这不是"没时间做完"，而是"没有工具能把我们的 RTL 变成网表"。**

留下可复用的资产：`sim_init.cpp` 的内部信号导出补丁、`gate/dump2trace.py`
（端口 dump → gatesim 轨迹，支持延迟/极性/掩码/串口-only 等选项）、
以及把单次验证从 6.5 分钟压到 **2 秒**的短窗口方法。

"""
t = t[:old_start] + new + t[old_end:]
p.write_text(t, encoding="utf-8")
print("§6.1 已更新")
