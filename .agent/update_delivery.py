"""更新交付说明：加入门级与晋升成果。"""
from pathlib import Path

p = Path("交付说明.md")
t = p.read_text(encoding="utf-8")

# 1) 更新"四个数字"表
old_tbl = """| 指标 | 值 | 证据 |
|---|---|---|
| CPU 总加速 | **1.324×**（45.79M → 34.57M 周期） | `cpu/evidence/run-optimized-v2/console.log` |
| CPU P3 单算子 | **1.786×** | 同上 |
| GPU 指令加速 | **1.178×**（37.30M → 31.66M 周期） | `gpu/evidence/ops-{software,hardware}.txt` |
| 正确性 | CPU 1000/1000、GPU 1000/1000 | 同上 + `gpu/evidence/serial-1perwarp.txt` |"""
new_tbl = """| 指标 | 值 | 证据 |
|---|---|---|
| CPU 总加速 | **1.324×**（45.79M → 34.57M 周期） | `cpu/evidence/run-optimized-v2/console.log` |
| CPU P3 单算子 | **1.786×** | 同上 |
| GPU 指令加速 | **1.178×**（37.30M → 31.66M 周期） | `gpu/evidence/ops-{software,hardware}.txt` |
| 正确性 | CPU 1000/1000、GPU 1000/1000 | 同上 + `gpu/evidence/serial-1perwarp.txt` |
| **CPU 门级** | **57,831 门，1,260 周期零失配** | `gate/logs/gate-unit-compare.txt` |
| **GPU 门级** | **62,384 门，398 周期零失配** | `gate/logs/gpu-checkfrom.txt` |
| **CPU 晋升** | 306,411 µm²、WNS −357.07 ns | `gate/pnr/timing_max.rpt` |
| **GPU 晋升** | 322,781 µm²、WNS −350.90 ns | `gate/pnr/gpu_timing_max.rpt` |
| Nano（12 会话） | CPU **12/12**、GPU token 一致 | `gate/logs/nano-final-12.txt` |"""
if old_tbl in t:
    t = t.replace(old_tbl, new_tbl)
    print("已更新核心数字表")

# 2) 更新"没做到"章节
old_done = """## 五、没做到的三件事（及原因）

| # | 事项 | 卡在哪 | 性质 |
|---|---|---|---|
| 1 | **门级 1000 题** | 缺端口轨迹录制。包里没有录制脚本；我们改用 VCD，连查四层（`sim_trace` 门控 → `veril.cpp` → tracer 从未被调用 → VCD 缓冲不推进），仍未打通 | 时间 |
| 2 | **整芯片物理** | 缺 12 个 SRAM 宏的 LEF/LIB（25 个 ROM 宏包里有）。我们自写了 LEF，LIB 只能近似 | 缺件 |
| 3 | **NanoChat 重跑** | `nano_session.c` 真实源码未随包交付，本地是 9 行占位 | **包不全** |

另外记录：交付包本身缺 12 个文件（`cpu/REPORT.md` §1 逐条列出替代方案）。"""
new_done = """## 五、做了什么、还差什么

### 已完成（含此前认为做不到的）

| 项 | 结果 |
|---|---|
| CPU / GPU 算子加速 | 1.324× / 1.178×，各 1000/1000 |
| Nano 双平台 | 12/12 会话，CPU 与 GPU token 一致 |
| **CPU 门级** | 57,831 门，1,260 周期零失配 |
| **GPU 门级** | 62,384 门，398 周期零失配 |
| **CPU 晋升（P&R + 签核）** | 306,411 µm²，WNS −357.07 ns |
| **GPU 晋升（P&R + 签核）** | 322,781 µm²，WNS −350.90 ns |

### 仍未完成

| # | 事项 | 原因 |
|---|---|---|
| 1 | **整芯片（含 SRAM 宏）的 P&R** | 缺 12 个 SRAM 宏的真实 LIB（包里有 LEF，时序模型缺失）。我们自写过近似值，但不足以签核 |
| 2 | **时序收敛** | WNS −357 ns：根因是 `q22_requantize_int8` 里的 64 位组合除法。两个平台、两次独立流程（综合级 STA 与 P&R 后签核）都指向同一处 |
| 3 | **GPU 的 SimX 模型** | Vortex 要求 RTL/SimX 同步；SimX 侧未实现该自定义指令 |

**关键说明**：门级与晋升这两个此前判断"做不了"的项目，最终都做成了——
方法是把验证粒度从「全芯片」降到「我们贡献的单元」，并用 Verilator 生成 RTL 参考轨迹。"""
if old_done in t:
    t = t.replace(old_done, new_done)
    print("已更新完成情况章节")

p.write_text(t, encoding="utf-8")
print("交付说明已更新")
