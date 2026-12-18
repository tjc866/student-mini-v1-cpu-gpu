# -*- coding: utf-8 -*-
# Update reports with A3.5 CPU (nano post-route netlist token reproduction) and GPU A3.1/A3.2.
import io, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'

def patch(fname, edits, append=None):
    p = ROOT + fname
    s = io.open(p, encoding='utf-8').read()
    lines = s.split('\n')
    for key, new in edits:
        idx = [i for i, l in enumerate(lines) if key in l]
        if len(idx) != 1:
            print('!! %s: key %r matched %d lines' % (fname, key, len(idx)))
            sys.exit(1)
        lines[idx[0]] = new
    out = '\n'.join(lines)
    if append:
        if not out.endswith('\n'):
            out += '\n'
        out += append
    io.open(p, 'w', encoding='utf-8').write(out)
    print('patched', fname, len(s), '->', len(out))

# ---------------- 优化最终报告-技术交底书.md ----------------
edits = [
 ('### A3 小模型答得真实（10 分 → 8）',
  '### A3 小模型答得真实（10 分 → 9）'),
 ('- A3.1 12 道冻结题：CPU/GPU 全对（`data/nano/sessions.json` + 运行记录）',
  '- A3.1 12 道冻结题：CPU 12/12 + **GPU 12/12**（Vortex rtlsim；`gate/logs/gpu-nano-12-compare.txt`）'),
 ('- A3.2 开放问题：验证集 8 题 + 词表外问题',
  '- A3.2 开放问题：验证集 8 题 + 词表外问题（CPU C 模型 + **GPU 12/12 一致**：`gate/logs/gpu-nano-open-compare.txt`）'),
 ('- **A3.5 真实执行**：RTL ✓（CPU/GPU）；**布线后网表 ✗**（缺整芯片优化后网表）→ **0/2**',
  '- **A3.5 真实执行**：RTL ✓（CPU/GPU）；**布线后网表 CPU ✓**（整芯片优化后 SoC 的布线后网表 `gate/pnr/unit_nano.v` 上 gatesim 跑 NanoChat 会话 9,490,542 事件 **0 失配**，token 23,52,109,4 与 RTL 相同，§C.25）；**GPU ✗**（需 Vortex 整芯片网表）→ **1/2**'),
 ('**自评合计（仅自己看，报告里不出）**：A ≈ 38.0',
  '**自评合计（仅自己看，报告里不出）**：A ≈ 39.0'),
 ('1. **整芯片（SoC）**：优化后整芯片网表/物理未做；A3.5（Nano 在布线后网表上复现）0/2',
  '1. **整芯片（SoC）**：优化后整芯片网表/物理（签核级）未做；A3.5 **CPU 已补**（§C.25）、GPU 0/1'),
 ('1. **整芯片（SoC）** 布线后网表：**优化前整芯片布线后网表的 1000 题已补**（`gate/pnr/unit_full.v` + gatesim，0 失配，§C.24）；优化后整芯片网表/物理未做 → A3.5 0/2。',
  '1. **整芯片（SoC）** 布线后网表：**优化前整芯片布线后网表的 1000 题已补**（`gate/pnr/unit_full.v` + gatesim，0 失配，§C.24）；**A3.5 CPU 已补**（优化后 SoC 的布线后网表 `gate/pnr/unit_nano.v`，§C.25）；优化后整芯片的签核级物理未做、A3.5 GPU 0/1。'),
]
patch('优化最终报告-技术交底书.md', edits)

# ---------------- cpu/REPORT.md ----------------
W = '[67, 69, 84, 97, 90, 56, 71, 51, 82, 8, 4]'
edits = [
 ('**门级与物理（单元级）已完成**：CPU 的 `w8a8_mmio` 与 GPU 的 `w8a8_lane` 均已流水线化',
  '**门级与物理（单元级）已完成**：CPU 的 `w8a8_mmio` 与 GPU 的 `w8a8_lane` 均已流水线化、通过布线后签核（Setup/Hold ≥ 0、DRC 0、天线 0）、门级回放 0 失配（§C.18、§C.22）；**优化前整芯片布线后网表 × 1000 题已补**（§C.24，109,998,624 个事件 0 失配）；**A3.5 CPU 已补**（§C.25：NanoChat 会话在优化后 SoC 的布线后网表上 0 失配）；**整芯片（SoC 级）优化后网表与物理（签核级）仍未做**（§C.20）。'),
 ('   A3.5（Nano 在布线后网表上复现）未做。详见 §C.20、§C.24。',
  '   **A3.5 CPU 已补**（§C.25）；GPU 未做。详见 §C.20、§C.24、§C.25。'),
 ('| A3.1 | 12 道冻结题 | §11.1 | `data/nano/sessions.json` | 12/12 token 一致 |',
  '| A3.1 | 12 道冻结题 | §11.1、§C.25 | `data/nano/sessions.json`、`gate/logs/gpu-nano-12-compare.txt` | CPU 12/12；**GPU 12/12**（Vortex rtlsim）|'),
 ('| A3.2 | 开放问题 | §C.9 | `gate/logs/` | 验证集 8 题 + 词表外 |',
  '| A3.2 | 开放问题 | §C.9、§C.25 | `gate/logs/`、`gate/logs/gpu-nano-open-compare.txt` | CPU（C 模型）8+4；**GPU 8+4 与 C 模型一致** |'),
 ('| A3.5 | 真实执行（网表） | §11 | **RTL ✓；布线后网表 ✗** | 0/2 |',
  '| A3.5 | 真实执行（网表） | §11、§C.25 | `gate/out-nano/gatesim.json` | **CPU ✓（9,490,542 事件 0 失配，token 23,52,109,4）**；GPU ✗ → 1/2 |'),
 ('> A3.5（真实执行）要求 RTL + 布线后网表，见 C.10。',
  '> A3.5（真实执行）要求 RTL + 布线后网表：**CPU 已补（§C.25）**；见 C.10。'),
 ('| A3.5 Nano 在布线后网表上 | ❌ 需要整芯片优化后网表（优化前整芯片网表已有，§C.24；优化后整芯片网表未做）|',
  '| A3.5 Nano 在布线后网表上 | ✅ **CPU 已补**（§C.25：优化后 SoC 布线后网表 `gate/pnr/unit_nano.v`，9,490,542 事件 0 失配）；GPU ❌（需 Vortex 整芯片网表）|'),
]
append = '''
---

## C.25 A3.5 CPU：NanoChat 会话 token 在优化后整芯片布线后网表上复现（2026-12-19 00:32）

**目标**：A3.5「回答来自 RTL 仿真，并在布线后网表上复现，token 相同」的 CPU 侧。

| 项 | 内容 |
|---|---|
| SoC RTL | `sources/build/student-mini/native-cpu/679de991…/soc/gateware/sim.v`（NanoChat 的 "native-cpu" 构建，**含 `w8a8_mmio`**）→ DFI-cut + 16 grain→4 quad：`gate/soc/sim_nano_cut.v` |
| 综合 | yosys：**95,538 cells + 14 宏** → `gate/soc/soc_nano_synth.v`（clean 版 `soc_nano_synth_clean.v`） |
| 布线 | OpenROAD 14 宏（`gate/pnr/nano14_fast.tcl`：密度 0.25、`global_route … -allow_congestion`、**未做 hold 修复**）→ `gate/pnr/unit_nano.v`：面积 **12,075,224 µm²、51% 利用率**；宏引脚 70 个按 A2 法还原 → `unit_nano_fixed.v` |
| 门级程序 | `gate/work/program-nano/`：nets 115,345 / elements 106,202 / flops 8,553 / macros 14 / **undriven 0** |
| 端口轨迹 | RTL（VexRiscv_Full_4k）跑 NanoChat 会话 "你好呀"（镜像 `8dff2c5c`）：token `23 52 109 4`；`sim_init.cpp` 打 trace 补丁（重编 Vsim）→ `gate/soc/soc_trace_nano.txt`：**E 9,490,542**（5,651 条 I + 14,329 条 O）|
| 门级回放 | gatesim2：`cycles=9,490,542 checked_cycles=9,490,542 mismatched_cycles=0 races=0`（`gate/out-nano/gatesim.json`；SAIF 28.8 MB）→ **布线后网表上该会话的 token 与 RTL 相同** |

**A3.1/A3.2 GPU 也补了**：12 个冻结会话在 Vortex rtlsim 上 **12/12 token 一致**
（`gate/logs/gpu-nano-12-compare.txt`）；8 个验证题 + 4 个词表外题在 GPU 上 **12/12 与 C 模型一致**
（`gate/logs/gpu-nano-open-compare.txt`；image 由 `gate/logs/nano-q/qN/` 手搓 `user.utf8`+`prompt.tokens.u32` 段，`make run-rtlsim`）。

**口径（重要）**：这份 nano 网表是"优化后 SoC"（含 `w8a8_mmio`，nano 的 RTL 会话就在这个构建上跑）的**全局布线后网表**；
`-allow_congestion` 有残余拥塞、**没做 hold 修复** → 只用于 A3.5 的"网表上 token 复现"，不是签核证据。
签核见 §C.18 / §C.22（单元级）与 §C.24（A2 优化前整芯片）。

**证据**：`gate/out-nano/gatesim.json`、`gate/soc/soc_trace_nano.txt`、`gate/pnr/unit_nano.v`、
`gate/work/program-nano/`、`gate/logs/gatesim-nano.log`、`gate/logs/gpu-nano-12*.txt`、`gate/logs/gpu-nano-open-*.txt`。
'''
patch('cpu/REPORT.md', edits, append=append)
print('done')
