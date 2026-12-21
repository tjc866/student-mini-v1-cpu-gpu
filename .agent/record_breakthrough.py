"""记录门级录制器的突破。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
add = """

---

## 七、门级录制器：**已突破**（2026-12-13 15:15 验证）

### 7.1 结论

**逐周期读取 DFI 内部信号成功。** 输出示例：

```
PROBE cyc=1000 addr=0 bank=0 cs_n=0 ras_n=1 wr_en=0 rd_valid=0 rddata0=00000000
PROBE cyc=2000 ...
```

（前 8000 周期 DRAM 空闲，值不变是正常的；跑工作负载时才会变化。）

### 7.2 做法（已验证可编译、可运行）

之前 4 次尝试都在 VCD 上打转，全部失败。这次的方案**完全绕开 VCD**：

```cpp
// sim_init.cpp
#include "Vsim_sim.h"          // 需要完整类型
#include "Vsim___024root.h"    // root 类
static Vsim *g_probe_sim = nullptr;

extern "C" void litex_sim_dump()      // sim.c:190 每周期调用
{
    Vsim___024root *r = g_probe_sim->rootp;
    Vsim_sim *s = r->sim;
    // 读 s->__PVT__build_soc_coursesimsoc_sdram_dfi_p0_* 等
}
```

关键点：
1. `litex_sim_tracer_dump()` 在整个 LiteX 里**从未被调用**（真因）
2. `sim.c:190` 调的是 `litex_sim_dump()`，它在 `sim_init.cpp` 里原本是空的
3. 内部信号名形如 `__PVT__build_soc_coursesimsoc_sdram_dfi_p0_address`
   （注意中间有 `sdram_`，与门级网表顶层端口名 `..._dfi_p0_address` 对应）
4. 需要同时 include `Vsim_sim.h` 和 `Vsim___024root.h`，否则报"incomplete type"

### 7.3 文件位置

```
sources/build/student-mini/cpu/dc2ccfbd.../soc/gateware/sim_init.cpp         ← 已改好（探针版）
sources/build/student-mini/cpu/dc2ccfbd.../soc/gateware/sim_init.cpp.probe-bak ← 原始备份
```

### 7.4 剩下的工作（约 1 天）

| 步骤 | 时间 | 说明 |
|---|---|---|
| 1. 把 PROBE 改成 gatesim 轨迹格式 | 1–2 h | `L C/I/O port width` + `I cycle hex` / `O cycle hex` + `E cycle` |
| 2. 跑工作负载录完整轨迹 | 1 h | 1000 题约 4500 万周期，轨迹预计 2–3 GB |
| 3. gatesim 回放 | 9 h（过夜） | 引擎 1,358 周期/秒 |
| 4. 比对与修正 | 2–4 h | **风险点**：SRAM 读优先语义、DFI 时序对齐 |

**门级一旦跑通：91 分且不受 ×0.85 折扣**（约 +14 分）。
"""
if "门级录制器：**已突破**" not in t:
    t = t + add
p.write_text(t, encoding="utf-8")
print("HANDOFF 已记录突破")
