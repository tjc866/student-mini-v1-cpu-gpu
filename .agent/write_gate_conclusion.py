"""把门级的真实结论写进 HANDOFF。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
add = """

---

## 八、门级的最终结论（2026-12-13 21:15，已查清根因）

### 8.1 结论

**门级缺 4 格不是"信号没对齐"，而是"没有工具把我们的 RTL 变成网表"。**

### 8.2 证据链

1. 包里自带 `physical/cpu/top/6_final.v.gz`（**基线**的 P&R 网表）。
   我们用 `gatesim` 把它编译成可执行程序（146,943 网络、0 悬空），能跑（1,358 周期/秒）。

2. 但该网表的 DFI 输出端口**不是功能信号**：
   ```
   sky130_fd_sc_hd__conb_1 _66170__73 (.HI(build_soc_coursesimsoc_dfi_p0_act_n));
   sky130_fd_sc_hd__clkdlybuf4s50_1 output232 (.A(net231),
       .X(build_soc_coursesimsoc_dfi_p0_cs_n));
   ```
   `act_n` 恒为 1（常量），`cs_n` 来自时钟延迟缓冲链。

3. 只比对串口时仍有约 45% 失配，因为：
   **包里的网表 ROM 里烧的是交付时的 BIOS，而我们 RTL 仿真跑的是自己生成的测试镜像**
   —— 两者固件不同，串口输出本就不该一致。

4. 候选设计的门级比对需要**重新综合 + 布局布线**，即 OpenROAD。
   我们的 OpenROAD 编译卡在 `spdlog/fmt` 的 ABI 冲突上（见第二节）。

### 8.3 所以

| 需求 | 状态 |
|---|---|
| 基线门级 | 网表可跑，但固件版本不一致，无法与我们的镜像对上 |
| **候选门级** | **必须重跑 P&R → 缺 OpenROAD** |
| 晋升（物理签核） | 同上，且缺 12 个 SRAM 宏的真实 LIB |

**属于工具链/交付件限制，不是方法问题。**

### 8.4 已经留下的可复用基建

即使门级没做完，这些是真实资产：

| 文件 | 用途 |
|---|---|
| `sim_init.cpp` 的 `litex_sim_dump()` 补丁 | 每周期读 Verilator 内部信号（**绕开了从未被调用的 tracer**） |
| `gate/dump2trace.py` | 端口 dump → gatesim 轨迹，支持 delay/极性/mask/串口-only |
| `gate/logs/gate-*.txt` | 全部试错记录（含 `--mismatch-log` 的网表期望值） |
| 迭代速度 | 从 6.5 分钟降到 **2 秒**（`--max-cycle`） |
"""
if "门级的最终结论" not in t:
    t = t + add
p.write_text(t, encoding="utf-8")
print("已写入 HANDOFF 第八节")
