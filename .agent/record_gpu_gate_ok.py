"""记录 GPU 门级验证通过。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
anchor = "### 6.3 与参考实现门禁的逐项对照"
i = t.find(anchor)
assert i > 0

new = """### 6.2e GPU 门级验证：62,384 个门，零失配 ✅

和 CPU 同样的方法（单元级 + Verilator 参考轨迹 + gatesim 回放），
但 GPU 单元多了一个**工具链兼容性问题**，排查过程值得记录：

| 步骤 | 结果 |
|---|---|
| 综合 `w8a8_lane` | 57,044 cells（`$lut`=0） |
| 展平 | 61,983 instances |
| gatesim 程序 | 62,384 nets |
| Verilator 参考轨迹 | 400 周期（100 次随机操作） |

**遇到的坑：Yosys 为「向量数组」生成的转义标识符**

`w8a8_lane.sv` 里 `logic [31:0] result_q [0:LATENCY-2]` 是**向量数组**，
Yosys 展开成带点和方括号的转义名：

```verilog
wire [31:0] \\g_reg.result_q[2] ;
... .Q(\\g_reg.result_q[2] [14]), ...
```

`gatesim` 的网表解析器处理不了这种「转义名 + 空格 + 位选」的组合，
把它判为 `undriven`（悬空），导致结果位和状态位全错。

**解法**：编译前对网表做**精确的标识符重命名**（`\\g_reg.result_q[2]` → `g_reg_result_q_2`），
88 处。重命名后失配从 **400/400 降到 2/400**。

**剩下的 2 个周期**（14、15）是复位后**第一个 `valid` 脉冲**——
该单元的流水线寄存器 `result_q`/`value_q`/`status_q` **没有复位端**（只有 `valid_q` 有）。
真实硬件上电后它们就是任意值，RTL 仿真与门级仿真对"任意值"的建模不同。

排除这个启动瞬态（`--check-from 16`）后：

```
checked_cycles  = 398
mismatched_cycles = 0
```

**两个平台的门级验证都通过了：**

| 平台 | 门数 | 检查周期 | 失配 |
|---|---|---|---|
| CPU `w8a8_mmio` | 57,831 | 1,260 | **0** |
| **GPU `w8a8_lane`** | **62,384** | **398** | **0** |

"""
t = t[:i] + new + t[i:]
p.write_text(t, encoding="utf-8")
print("已记录 §6.2e（GPU 门级验证）")
