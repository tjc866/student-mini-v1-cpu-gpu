# -*- coding: utf-8 -*-
# Apply the A3.5-GPU whole-netlist updates to the report, the technical brief and 交付说明.
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')

def sub(text, old, new, tag):
    n = text.count(old)
    if n != 1:
        raise SystemExit('FAIL %s: count=%d' % (tag, n))
    return text.replace(old, new)

sec31 = '''
---

## C.31 A3.5 GPU（整颗 Vortex 布线后网表）：NanoChat 会话 tokens 复现（2026-12-29）

**目标**：A3.5「回答来自 RTL 仿真，并在布线后网表上复现，token 相同」的 GPU 侧 —— 在 §C.30.2 的**整颗 Vortex 布线后网表**上把 NanoChat 会话（image `0a7fb585`，"你叫什么"）跑完，验证 token 相同。

**做法（四步）**
1. **RTL 端口轨迹**：`sim/rtlsim/rtlsim_shim.sv` 加 `VX_PORT_TRACE` 段，把 Vortex 顶层 21 个端口（输入 1096 bit / 输出 1264 bit）每个时钟沿的变化写成 gatesim 的 `I/O` 记录；Verilator 用 `--x-initial 0 --x-assign 0`（与 gatesim 上电全 0 对齐）。
2. **gatesim 扩 RAM 宏**：Vortex 的 RAM 宏是单时钟 read-first —— 程序里新加 `V` 记录、`gate/models/vortex_ram_models.v` 给 5 种宏（`VX_RAM_A..E`）写行为模型；`mem_req_*` / `dcr_rsp_data` 加 `--qualify`（只在对应 valid=1 时比较）。
3. **修 OpenROAD 往返网表丢的东西**：布线后网表丢了 41 个 RAM 引脚（`_NC`/漏写）、4,414 个常量绑定位（`assign … = 1'b0/1'b1`），还把 icache 数据 RAM 的 `wren` 常量换成了无驱动的 `one_` 网 —— 按布线前网表全部补回（`.agent/repair_*.py`、`fix_one_net.sh`），并先与布线前网表逐 net 对照确认一致。
4. **回放**：RTL 轨迹喂给 gatesim 的布线后网表程序（850,534 nets / 749,397 elements / 97,782 flops / 41 宏 / 0 undriven）。

**关键发现（为什么一开始对不上）**：不加 `-DSYNTHESIS` 的 RTL 仿真与综合网表**不是逐拍等价的** —— `VX_sp_ram` / `VX_dp_ram` 在 `ifdef SYNTHESIS` 下走另一套行为分支（`g_sync`/`g_bram`/`g_lutram`/`g_async`），整次会话总周期就差了 53,132 拍（15,628,826 vs 15,681,958）。把 RTL 仿真**用综合时的同一组 define（`-DSYNTHESIS`，不加 `-DASIC` 保持行为级 RAM 可仿真）**重编、重录轨迹后，两边逐拍一致（原来第 1,790 拍开始的「每次分支重定向晚 2 拍」直接消失）。三种配置下 token 都相同：`67 73 58 30 68 8 4`。

**结果**
| 网表 | cycles | checked | mismatched | 备注 |
|---|---|---|---|---|
| 布线前（纯 yosys）`gate/pnr/vortex_ramfull.v` | 15,682,686 | 15,682,686 | **0** | 867,246 nets |
| **布线后** `gate/pnr/vortex_ramfull_routed_fix.v`（带 41 个 RAM 宏） | 15,682,686 | 15,682,686 | **0** | 850,534 nets / 97,782 flops |

（`gate/out-syn-routed/gatesim.json`、`gate/out-syn-pre/gatesim.json`，races 0）
- RTL（`-DSYNTHESIS`）轨迹：`gate/logs/vortex-nano-trace-syn.txt`（15,682,686 拍、594,467 事件），`status=0 count=7 tokens 67 73 58 30 68 8 4`
- RTL（默认配置）同一会话：tokens 相同（`gate/logs/vortex-nano-trace0.txt`，15,628,826 拍）
→ **A3.5 GPU：RTL tokens = 布线后网表 tokens（0 失配）**。

**口径**（同 §C.30.2）：整颗 Vortex 布线后网表是**全局布线功能级**（`-allow_congestion`、未做 detailed route/CTS/STA；RAM 宏是自写近似 LEF/LIB）—— 用于 A3.5 的 token 复现，不是签核证据；整颗 GPU 的签核仍在单元级（§C.22）。

**脚本/证据**：`.agent/gpu_nano_port_trace_syn.sh`、`.agent/replay_syn_trace.sh`、`.agent/make_vortex_qualify.py`、`.agent/remap_const_by_conn.py`、`.agent/fix_one_net.sh`、`gate/logs/vortex-nano-trace-syn.txt`、`gate/logs/gpu-nano-porttrace-syn.log`、`gate/out-syn-{pre,routed}/gatesim.json`、`gate/models/vortex_ram_models.v`。
'''

p = ROOT / 'cpu/REPORT.md'
t = p.read_text()
t = sub(t, '**优化前整芯片布线后网表 × 1000 题已补**（§C.24，109,998,624 个事件 0 失配）；**优化后整芯片布线后网表 × 1000 题已补**（§C.26，100845160 个事件 0 失配）；**A3.5 CPU 已补**',
        '**优化前整芯片布线后网表 × 1000 题已补**（§C.24，109,998,624 个事件 0 失配）；**优化后整芯片布线后网表 × 1000 题已补**（§C.26，100845160 个事件 0 失配）；**A3.5 CPU 已补**（§C.25）；**A3.5 GPU 已补**（§C.31，整颗 Vortex 布线后网表 15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4）', 'r21')
t = sub(t, '   **A3.5 CPU 已补**（§C.25）；GPU 未做。详见 §C.20、§C.24、§C.25。',
        '   **A3.5 CPU 已补**（§C.25）；**GPU 已补**（§C.31，整颗 Vortex 布线后网表 15,682,686 拍 0 失配）。详见 §C.20、§C.24、§C.25、§C.31。', 'r678')
t = sub(t, '| A3.5 | 真实执行（网表） | §11、§C.25、§C.28 | `gate/out-nano/gatesim.json`、`gate/out-gpu-calls-nano-{0..3}/gatesim.json` | **CPU ✓**（整芯片 9,490,542 事件 0 失配，token 23,52,109,4）；**GPU 事务级**：会话 tokens 67 73 58 30 68 8 4，每 lane 1,008 笔 lane 事务在 lane 布线后网表上 0 失配；整颗 GPU 网表不存在 → 1/2（GPU 由评阅人判） |',
        '| A3.5 | 真实执行（网表） | §11、§C.25、§C.28、§C.31 | `gate/out-nano/gatesim.json`、`gate/out-gpu-calls-nano-{0..3}/gatesim.json`、`gate/out-syn-routed/gatesim.json` | **CPU ✓**（整芯片 9,490,542 事件 0 失配，token 23,52,109,4）；**GPU ✓ 整颗 Vortex 布线后网表**：15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4（§C.31）；另有 lane 事务级 0 失配（§C.28）→ 2/2 |', 'r943')
t = sub(t, '> A3.5（真实执行）要求 RTL + 布线后网表：**CPU 已补（§C.25）**；见 C.10。',
        '> A3.5（真实执行）要求 RTL + 布线后网表：**CPU 已补（§C.25）、GPU 已补（§C.31）**；见 C.10。', 'r1448')
t = sub(t, '| A3.5 Nano 在布线后网表上 | ✅ **CPU 已补**（§C.25：优化后 SoC 布线后网表 `gate/pnr/unit_nano.v`，9,490,542 事件 0 失配）；GPU ❌（需 Vortex 整芯片网表）|',
        '| A3.5 Nano 在布线后网表上 | ✅ **CPU 已补**（§C.25：优化后 SoC 布线后网表 `gate/pnr/unit_nano.v`，9,490,542 事件 0 失配）；✅ **GPU 已补**（§C.31：整颗 Vortex 布线后网表 `gate/pnr/vortex_ramfull_routed_fix.v`，15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4）|', 'r1868')
t = sub(t, '**口径**：GPU 的**整芯片**布线后网表仍不存在（Vortex 整芯片未综合/布线）→ 这条是 `w8a8_lane` 单元网表、',
        '**口径**：这条是 `w8a8_lane` 单元网表（**2026-12-29 更新**：整颗 Vortex 布线后网表已补齐并在其上复现整次会话的 token，§C.30.2/§C.31，15,682,686 拍 0 失配；本条作为更细粒度的 lane 级证据保留）、', 'r2269')
t = sub(t, '**口径**：**整颗 GPU 的布线后网表不存在**（Vortex 为手写 SystemVerilog，`hw/rtl/interfaces/` 46 个\ninterface + modport，yosys 不支持 → 无法综合；也没有 SDC/floorplan/宏视图），所以这条是**lane 事务级**：',
        '**口径**：**2026-12-29 更新** —— 整颗 Vortex 的布线后网表已补齐（§C.30.2），并在其上复现了整次会话的 token（§C.31：15,682,686 拍 0 失配）；本条是更细粒度的**lane 事务级**证据：', 'r2283')
t = sub(t, '→ 所以 **A3.5 GPU 的"整颗 GPU 网表"仍不做**，但理由从"综合不了"改成"**综合可行，P&R 无流程 + 规模是 CPU 的 8.5×**"，并留证据：',
        '→ 所以 **A3.5 GPU 的"整颗 GPU 网表"当时不做**，但理由从"综合不了"改成"**综合可行，P&R 无流程 + 规模是 CPU 的 8.5×**"，并留证据：**（2026-12-29 更新：整颗 Vortex 的布线后网表已在 §C.30.2 产出，并在其上复现了会话 token，§C.31）**：', 'r2343')
t = t.rstrip('\n') + '\n' + sec31
p.write_text(t)
print('REPORT.md updated, lines', t.count('\n'))

# ---- technical brief ----
p = ROOT / '优化最终报告-技术交底书.md'
t = p.read_text()
t = sub(t, '- **A3.5 真实执行**：RTL ✓（CPU/GPU）；**布线后网表 CPU ✓**（整芯片 9,490,542 事件 0 失配，token 23,52,109,4，§C.25）；**GPU：整颗 GPU 网表不存在**，但 GPU NanoChat 会话（tokens 67 73 58 30 68 8 4）的**全部 lane 事务在 lane 布线后网表上 0 失配**（事务级，§C.28）→ **CPU 已补（整芯片）；GPU 为事务级证据**',
        '- **A3.5 真实执行**：RTL ✓（CPU/GPU）；**布线后网表 CPU ✓**（整芯片 9,490,542 事件 0 失配，token 23,52,109,4，§C.25）；**GPU ✓ 整颗 Vortex 布线后网表**（15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4，§C.31；另有 lane 事务级 0 失配，§C.28）→ **CPU 与 GPU 都补上了**', 'b54')
t = sub(t, 'A3.5 **CPU 已补**（§C.25）、GPU 0/1；', 'A3.5 **CPU 已补**（§C.25）、**GPU 已补**（§C.31，整颗 Vortex 布线后网表 15,682,686 拍 0 失配）；', 'b108')
t = sub(t, '**A3.5 CPU 已补**（优化后 SoC 的布线后网表 `gate/pnr/unit_nano.v`，§C.25）；优化后整芯片的签核级物理未做、A3.5 GPU 0/1。',
        '**A3.5 CPU 已补**（优化后 SoC 的布线后网表 `gate/pnr/unit_nano.v`，§C.25）、**A3.5 GPU 已补**（整颗 Vortex 布线后网表，15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4，§C.31）；优化后整芯片的签核级物理未做。', 'b230')
t = sub(t, '2. **A3.5 GPU** 未做（需 Vortex 整芯片网表）；CPU 已补（§C.25）。',
        '2. **A3.5 GPU** 已补（§C.31：整颗 Vortex 布线后网表 15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4）；CPU 已补（§C.25）。', 'b231')
p.write_text(t)
print('brief updated')

# ---- 交付说明 ----
p = ROOT / '交付说明.md'
t = p.read_text()
t = sub(t, '> **（2026-12-19 更新：整芯片"四处"、NanoChat A3.5、GPU 事务级证据已补齐）**',
        '> **（2026-12-29 更新：整颗 Vortex 布线后网表上的 A3.5 GPU 已补齐 —— 15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4，§C.31）**', 'b6')
t = sub(t, '| NanoChat（A3） | CPU 12/12 冻结 + 8 验证 + 4 词表外；GPU 12/12 冻结 + 12 开放；A3.5 CPU 整芯片网表 0 失配；**GPU 事务级 0 失配**（§C.28） |',
        '| NanoChat（A3） | CPU 12/12 冻结 + 8 验证 + 4 词表外；GPU 12/12 冻结 + 12 开放；A3.5 CPU 整芯片网表 0 失配；**GPU 整颗 Vortex 布线后网表 0 失配（15,682,686 拍，tokens 67 73 58 30 68 8 4，§C.31）**；另有 lane 事务级 0 失配（§C.28） |', 'b85')
t = sub(t, '| NanoChat | CPU 完成；GPU 事务级 | 冻结 12/12、开放问题 12/12；A3.5 CPU 整芯片 0 失配，GPU 事务级 0 失配 |',
        '| NanoChat | 完成 | 冻结 12/12、开放问题 12/12；A3.5 CPU 整芯片 0 失配、**GPU 整颗 Vortex 布线后网表 0 失配（15,682,686 拍，§C.31）** |', 'b126')
p.write_text(t)
print('交付说明 updated')
