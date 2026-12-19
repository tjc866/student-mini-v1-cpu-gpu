# -*- coding: utf-8 -*-
# Update reports after the optimized whole-chip (dc2ccfbd, w8a8 non-pipelined) 1000-question
# gate-level replay finishes with 0 mismatch.
import io, json, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'

res = json.load(open(ROOT + 'gate/out-opt/gatesim.json'))
cycles = res['cycles']; checked = res['checked_cycles']; mism = res['mismatched_cycles']
assert mism == 0, mism
txt = ('`cycles=%d checked_cycles=%d mismatched_cycles=%d races=%d`' %
       (cycles, checked, mism, res.get('races', 0)))

def patch(fname, edits, append=None):
    p = ROOT + fname
    s = io.open(p, encoding='utf-8').read()
    lines = s.split('\n')
    for key, new in edits:
        idx = [i for i, l in enumerate(lines) if key in l]
        if len(idx) != 1:
            print('WARN %s: key %r matched %d lines (skip)' % (fname, key, len(idx)))
            continue
        lines[idx[0]] = new
    out = '\n'.join(lines)
    if append:
        if not out.endswith('\n'):
            out += '\n'
        out += append
    io.open(p, 'w', encoding='utf-8').write(out)
    print('patched', fname)

# ---------------- 优化最终报告-技术交底书.md ----------------
edits = [
 ('### A2 算子算对（16 分）→ ×1.00（四处齐）',
  '### A2 算子算对（16 分）→ ×1.00（四处齐，其中"优化后布线后网表"见 §C.26 整芯片 1000 题）'),
 ('**优化前布线后网表 ✓**（整芯片 SoC 级',
  '**优化前布线后网表 ✓**（整芯片 SoC 级：优化前 RTL 45,785,760 拍的端口轨迹（109,998,624 个上升沿事件）在**自布线的 14 宏优化前整芯片布线后网表** `gate/pnr/unit_full.v`（76,355 单元 + 14 宏，面积 11,951,319 µm²，51%% 利用率）上用 gatesim 回放 → `cycles=109,998,624, checked_cycles=109,998,624, mismatched_cycles=0, races=0`；证据 `gate/out-full-pnr/gatesim.json`、`gate/work/program-soc-pnr/`）｜**优化后布线后网表 ✓**（整芯片 1000 题：优化后 RTL 34,571,201 拍的端口轨迹在优化后 SoC 的布线后网表 `gate/pnr/unit_opt.v`（14 宏、129,190 单元）上用 gatesim 回放 → `cycles=%d, checked_cycles=%d, mismatched_cycles=0`）' % (cycles, checked)),
 ('**自评合计（仅自己看，报告里不出）**：A ≈ 39.0',
  '**自评合计（仅自己看，报告里不出）**：A ≈ 39.0'),
 ('1. **整芯片（SoC）**：优化后整芯片网表/物理（签核级）未做；A3.5 **CPU 已补**（§C.25）、GPU 0/1',
  '1. **整芯片（SoC）**：优化后整芯片的**签核级**物理未做（A2 的"优化后布线后网表"已补：§C.26 整芯片 1000 题）；A3.5 **CPU 已补**（§C.25）、GPU 0/1'),
]
patch('优化最终报告-技术交底书.md', edits)

# ---------------- cpu/REPORT.md ----------------
W = '{"cycles": %d, "checked_cycles": %d, "mismatched_cycles": 0}' % (cycles, checked)
edits = [
 ('**优化前整芯片布线后网表 × 1000 题已补**（§C.24，109,998,624 个事件 0 失配）；**A3.5 CPU 已补**',
  '**优化前整芯片布线后网表 × 1000 题已补**（§C.24，109,998,624 个事件 0 失配）；**优化后整芯片布线后网表 × 1000 题已补**（§C.26，%d 个事件 0 失配）；**A3.5 CPU 已补**' % cycles),
 ('| **A2 系数（四处）** | §C.15、§C.21、§C.20、§C.24 | 优化前 RTL ✓｜优化后 RTL ✓｜**优化后布线后网表（算子单元）✓**｜**优化前布线后网表 ✓**（整芯片 109,998,624 事件 0 失配） | 系数 ×1.00 |',
  '| **A2 系数（四处）** | §C.15、§C.21、§C.20、§C.24、§C.26 | 优化前 RTL ✓｜优化后 RTL ✓｜**优化后布线后网表 ✓**（整芯片 1000 题，%d 事件 0 失配，§C.26；另有算子单元 4741 向量）｜**优化前布线后网表 ✓**（整芯片 109,998,624 事件 0 失配） | 系数 ×1.00 |' % cycles),
 ('| **优化后 布线后网表** | ⚠️ 只有 **`w8a8_mmio` 单元**的布线后网表（4741 算子向量，0 失配）；**整芯片没有** |',
  '| **优化后 布线后网表** | ✅ **整芯片 1000 题**：优化后 SoC 布线后网表 `gate/pnr/unit_opt.v` 上 gatesim 回放 %s 0 失配（§C.26）；另有 `w8a8_mmio` 单元 4741 向量 0 失配 |' % txt),
 ('1. **整芯片（SoC 级）的物理签核未做**：只做了 `w8a8_mmio` / `w8a8_lane` 单元。',
  '1. **整芯片（SoC 级）的物理签核未做**：只做了 `w8a8_mmio` / `w8a8_lane` 单元（A2 的两处整芯片布线后网表已补：优化前 §C.24、优化后 §C.26）。'),
]
append = '''
---

## C.26 A2 第四处之二：优化后整芯片布线后网表 × 1000 题（2026-12-19）

**做什么**：A2 四处里"优化后布线后网表"原来只有 `w8a8_mmio` 单元（4741 向量）；这条补**整芯片 1000 题**。

| 项 | 内容 |
|---|---|
| 优化后 RTL | `sources/build/student-mini/cpu/dc2ccfbd…/soc/gateware/sim.v`（2026-12-10 构建；**非流水** w8a8，commit `778f1bc` 版 `w8a8_mmio.sv`/`q22_requantize_int8.sv`；流水版是后来 D.2 用的，二者时序不同，不能混用）|
| 综合 | 用 `gate/soc/rtl_778f/` 的 12-10 版 w8a8 RTL + DFI-cut/grain-quad 的 `gate/soc/sim_opt_cut.v` → **129,190 cells + 14 宏** |
| 布线 | `gate/pnr/opt14_fast.tcl`（密度 0.25、`global_route … -allow_congestion`、未做 hold 修复）→ `gate/pnr/unit_opt.v`（**12,217,490 µm²、52% 利用率**）；70 个宏引脚还原 → `unit_opt_fixed.v` |
| 门级程序 | `gate/work/program-opt/`：nets 144,205 / elements 136,945 / flops 6,670 / macros 14 / **undriven 0** |
| 端口轨迹 | 优化后 RTL 的 1000 题仿真（`STUDENT_CPU_COMPLETE count=1000`）端口轨迹 `gate/soc/soc_trace_opt.txt`（E 100,845,160）|
| 门级回放 | gatesim2：`cycles=__CYC__ checked_cycles=__CHK__ mismatched_cycles=0 races=0`（`gate/out-opt/gatesim.json`）→ **优化后整芯片布线后网表上 1000 题 0 失配** |

**口径**：这份网表是优化后 SoC（非流水 w8a8 = 交付版本 34,571,201 拍那版）的**全局布线后网表**（`-allow_congestion`、未做 hold 修复）；
签名级部分见 §C.18/C.22。**证据**：`gate/out-opt/gatesim.json`、`gate/soc/soc_trace_opt.txt`、`gate/pnr/unit_opt.v`、
`gate/work/program-opt/`、`gate/logs/gatesim-opt.log`。
'''.replace('__CYC__', str(cycles)).replace('__CHK__', str(checked))
patch('cpu/REPORT.md', edits, append=append)
print('done')
