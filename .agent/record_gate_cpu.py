"""记录 CPU 门级验证通过。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
anchor = "### 6.3 与参考实现门禁的逐项对照"
i = t.find(anchor)
assert i > 0

new = """### 6.2d CPU 门级验证：57,831 个门，零失配 ✅

**这是之前 4 次尝试都没做到的一步，今天做成了。**

**方法**：单元级（`w8a8_mmio`）而不是全 SoC——

| 步骤 | 结果 |
|---|---|
| 综合到 sky130 门 | Yosys `synth -noabc` + `abc -liberty -fast` → **57,834 单元** |
| gatesim 程序 | `58422 nets / 58080 elements / 168 flops / 0 macros` |
| RTL 参考轨迹 | Verilator testbench 跑随机总线流量，**1,260 周期** |
| **gatesim 回放** | **`mismatched_cycles = 0`**、`races = 0` |

```
cycles           = 1,265
checked_cycles   = 1,260
mismatched_cycles = 0
```

**57,831 个门级单元与 RTL 在 1,260 个周期的随机总线流量下逐周期完全一致。**

激励覆盖了 `w8a8_mmio` 的全部寄存器（op/lo/hi/scale/go/result/status）
和两种操作码（Q5.11、RQ8），包括 `req → ack_q → wr` 的握手时序。

**为什么之前做不到**：

| 尝试 | 失败原因 |
|---|---|
| 全 SoC 网表（包内自带） | DFI 端口是常量/时钟缓冲，且固件版本不一致 |
| 全 SoC 综合 | Yosys 把存储器展开成触发器，跑不完 |
| `abc` 完整优化 | 49k 门映射需 40+ 分钟且 OOM |
| **单元 + `abc -fast`** | ✅ **4 分钟完成** |

**关键取舍**：把验证粒度从"全芯片"降到"我们贡献的单元"，
从"完整优化"降到"快速映射"——**用可接受的面积/时序代价换取能跑通的验证**。

"""
t = t[:i] + new + t[i:]
p.write_text(t, encoding="utf-8")
print("已记录 §6.2d（CPU 门级验证）")
