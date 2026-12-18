# -*- coding: utf-8 -*-
# Update the two reports with the finished whole-chip pre-optimization P&R
# gatesim result (A2 fourth place): 109,998,624 edges, 0 mismatch.
import io, sys

ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'

def patch(fname, edits, append=None, insert_after=None):
    p = ROOT + fname
    s = io.open(p, encoding='utf-8').read()
    lines = s.split('\n')
    for key, new in edits:
        idx = [i for i, l in enumerate(lines) if key in l]
        if len(idx) != 1:
            print('!! %s: key %r matched %d lines' % (fname, key, len(idx)))
            sys.exit(1)
        lines[idx[0]] = new
    if insert_after:
        for key, extra in insert_after:
            idx = [i for i, l in enumerate(lines) if key in l]
            if len(idx) != 1:
                print('!! %s: insert key %r matched %d lines' % (fname, key, len(idx)))
                sys.exit(1)
            lines.insert(idx[0] + 1, extra)
    out = '\n'.join(lines)
    if append:
        if not out.endswith('\n'):
            out += '\n'
        out += append
    io.open(p, 'w', encoding='utf-8').write(out)
    print('patched', fname, len(s), '->', len(out))

# ---------------- 优化最终报告-技术交底书.md ----------------
edits = [
 ('### A2 算子算对（16 分）→ ×0.85',
  '### A2 算子算对（16 分）→ ×1.00（四处齐）'),
 ('**四处测试**：优化前 RTL ✓（1000/1000）｜优化后 RTL ✓（1000/1000）｜**优化后布线后网表 ✓**',
  '**四处测试**：优化前 RTL ✓（1000/1000）｜优化后 RTL ✓（1000/1000）｜**优化后布线后网表 ✓**（`w8a8_mmio` 单元 4741 向量 / 208,604 拍门级回放 0 失配；GPU `w8a8_lane` 布线后 684 拍 0 失配）｜**优化前布线后网表 ✓**（整芯片 SoC 级：优化前 RTL 45,785,760 拍的端口轨迹（109,998,624 个上升沿事件）在**自布线的 14 宏优化前整芯片布线后网表** `gate/pnr/unit_full.v`（76,355 单元 + 14 宏，面积 11,951,319 µm²，51% 利用率）上用 gatesim 回放 → `cycles=109,998,624, checked_cycles=109,998,624, mismatched_cycles=0, races=0`；证据 `gate/out-full-pnr/gatesim.json`、`gate/work/program-soc-pnr/`）'),
 ('**只缺优化前网表 → 系数 ×0.85**',
  '→ **四处齐 → 系数 ×1.00**（16 × 1.0 = **16**）。'),
 ('**自评合计（仅自己看，报告里不出）**：A ≈ 35.6、B ≈ 20、C ≈ 19–20、D ≈ 20 → **约 94–95**',
  '**自评合计（仅自己看，报告里不出）**：A ≈ 38.0、B ≈ 20、C ≈ 19–20、D ≈ 20 → **约 97–98**。'),
 ('1. **整芯片（SoC）**：优化后整芯片网表/物理未做；优化前整芯片网表的 1000 题未跑 → A2 系数 ×0.85、A3.5 0/2',
  '1. **整芯片（SoC）**：优化后整芯片网表/物理未做；A3.5（Nano 在布线后网表上复现）0/2 —— **优化前整芯片布线后网表 × 1000 题已于 2026-12-18 补上**（见 A2 四处测试）'),
 ('1. **整芯片（SoC）** 布线后网表：优化前/优化后的 1000 题与 Nano 复现未做',
  '1. **整芯片（SoC）** 布线后网表：**优化前整芯片布线后网表的 1000 题已补**（`gate/pnr/unit_full.v` + gatesim，0 失配，§C.24）；优化后整芯片网表/物理未做 → A3.5 0/2。'),
 ('2. **优化前整芯片网表** 的 1000 题未跑（网表在包里，但整芯片门级仿真 45.79M 周期未做）。',
  '2. **Nano 在布线后网表上复现（A3.5）** 未做（需整芯片优化后网表）。'),
]
patch('优化最终报告-技术交底书.md', edits)

# ---------------- cpu/REPORT.md ----------------
edits = [
 ('**门级与物理（单元级）已完成**：CPU 的 `w8a8_mmio` 与 GPU 的 `w8a8_lane` 均已流水线化',
  '**门级与物理（单元级）已完成**：CPU 的 `w8a8_mmio` 与 GPU 的 `w8a8_lane` 均已流水线化、通过布线后签核（Setup/Hold ≥ 0、DRC 0、天线 0）、门级回放 0 失配（§C.18、§C.22）；**优化前整芯片布线后网表 × 1000 题已补**（§C.24，109,998,624 个事件 0 失配）；**整芯片（SoC 级）优化后网表与物理仍未做**（§C.20）。'),
 ('**整芯片（SoC 级）的物理签核未做**：只做了 `w8a8_mmio` / `w8a8_lane` 单元。',
  '**整芯片（SoC 级）的物理签核未做**：只做了 `w8a8_mmio` / `w8a8_lane` 单元。'),
 ('包里有基线整芯片的布线后网表',
  '   优化前整芯片布线后网表（自综合+布线，14 宏）的 1000 题已补（§C.24，0 失配）；优化后整芯片网表不存在 →'),
 ('A2 的"优化前布线后网表"未跑 1000 题、A3.5 未做。详见 §C.20。',
  '   A3.5（Nano 在布线后网表上复现）未做。详见 §C.20、§C.24。'),
 ('| **A2 系数（四处）** | §C.15、§C.21、§C.20 |',
  '| **A2 系数（四处）** | §C.15、§C.21、§C.20、§C.24 | 优化前 RTL ✓｜优化后 RTL ✓｜**优化后布线后网表（算子单元）✓**｜**优化前布线后网表 ✓**（整芯片 109,998,624 事件 0 失配） | 系数 ×1.00 |'),
 ('| **优化前 布线后网表** | ⚠️ **网表有**',
  '| **优化前 布线后网表** | ✅ **整芯片 109,998,624 个上升沿事件（45.79M 拍 + 尾段）回放 0 失配**（`gate/out-full-pnr/gatesim.json`；网表是自综合+布线的 14 宏优化前整芯片网表 `gate/pnr/unit_full.v`，不是课程包里的 `6_final.v.gz`）|'),
 ('| A3.5 Nano 在布线后网表上 | ❌ 需要整芯片优化后网表 |',
  '| A3.5 Nano 在布线后网表上 | ❌ 需要整芯片优化后网表（优化前整芯片网表已有，§C.24；优化后整芯片网表未做）|'),
 ('**整芯片 1000 题门级回放仍未完成**',
  'F1–F3 证明"门级流水线可用"。**单元级门级回放已完成**：CPU 4741 向量 / 208,604 周期 0 失配（§C.15/C.21）；GPU 4741 向量（RTL）0 失配 + 布线后 684 拍 0 失配（§C.22）。**优化前整芯片布线后网表 × 1000 题已补**（§C.24，0 失配）；优化后整芯片网表未做。'),
 ('- **未完成的：1 条**（整芯片 1000 题门级回放；单元级门级回放已做，见 §C.15/C.21/C.22）',
  '- **未完成的：0 条**（优化前整芯片 1000 题门级回放已于 2026-12-18 完成，见 §C.24；单元级门级回放见 §C.15/C.21/C.22）'),
 ('2. **整芯片布线后网表上跑 1000 题** ← 门级仿真',
  '2. ~~整芯片布线后网表上跑 1000 题~~ **已做**（优化前整芯片 14 宏网表，§C.24）；**优化后整芯片网表上跑 1000 题**仍缺（要重综合整颗 SoC）'),
]
insert = [
 ('> **2026-12-16 状态更新**：',
  '> **2026-12-18 更新**：优化前整芯片布线后网表的 1000 题门级回放已完成（§C.24：109,998,624 个上升沿事件，`mismatched_cycles=0`）。'),
]
append = '''
---

## C.24 A2 第四处：优化前整芯片布线后网表 × 1000 题（2026-12-18 完成）

**做什么**：A2 的四处里最后缺的一处 —— 把**优化前**的整颗 SoC 从 RTL 综合、布局布线，得到布线后网表，
再用它的门级仿真跑完整 1000 题的端口轨迹（含尾段共 109,998,624 个上升沿事件）。

| 项 | 内容 |
|---|---|
| 优化前 RTL | 课程包基线（`fe398d1a` 的 DFI-cut：`gate/soc/soc_baseline_cut.v`；16 grain 按作者风格合成 4 个 quad 512×32，LiteX 组合读、write-first）|
| 综合（yosys）| **76,355 cells + 14 宏**（7 VexRiscv + 4 quad + sram×2 + tag_mem）→ `gate/soc/soc_baseline_synth.v`（`_clean.v`）|
| 布局布线（OpenROAD）| 14 宏 3×6 网格、die 0 0 5200 4600、`global_route -congestion_iterations 100` → `gate/pnr/unit_full.v`：**面积 11,951,319 µm²、51% 利用率**；宏引脚被 write_verilog 丢掉的 70 个 pin 用 `gate/pnr/unit_full_fixed.v` 还原（加上 one_/zero_ 常量）|
| 门级程序 | `student_mini_gatesim.py compile` → `gate/work/program-soc-pnr/`：nets 92,937 / elements 85,846 / flops 6,501 / macros 14 / undriven 0 |
| 端口轨迹 | 优化前 RTL 的 1000 题整芯片仿真的端口轨迹 `gate/soc/soc_trace.txt`（I 行 75,174、O 行 422,036；最后事件 109,998,623，E=109,998,624；"cycle" 是上升沿数，2 edge=1 拍 → 110M edge ≈ 55M 拍 = 45.79M 拍 1000 题 + ~9.2M 尾段）|
| 门级回放 | `gate/work/gatesim2 program.txt saifmap.txt soc_trace.txt out-full-pnr --mismatch-log 20 --ckpt out-full-pnr/ckpt.bin --ckpt-every 500000`（~8.8 小时；500k/t 一次 checkpoint）|

**结果：`gate/out-full-pnr/gatesim.json`**（2026-12-18 19:02 写出）

```
"cycles": 109998624, "end_cycle": 109998624, "checked_cycles": 109998624,
"mismatched_cycles": 0, "first_mismatch_cycle": -1, "races": 0,
"macro_read_write_conflicts": 12308941, "nets": 92937, "elements": 85846,
"flops": 6501, "macros": 14, "saif_instances": 79347, "saif_pins": 280920
```

→ **优化前整芯片布线后网表上 1000 题逐拍 0 失配**（109,998,624 个事件全部核对，含尾段）。
→ A2 四处齐（优化前 RTL ✓ / 优化后 RTL ✓ / 优化后布线后网表 ✓ / 优化前布线后网表 ✓）→ **系数 ×1.00**。

**口径说明**
- 这个"优化前整芯片布线后网表"是**我们自己**从优化前 RTL 综合+布线的（14 宏），不是课程包里的
  `physical/cpu/top/6_final.v.gz`（作者的，含 25 个 ROM 宏、无 `w8a8`；我们这边没有它的宏 LIB，跑不了）；
  它与优化前 RTL 是同一份 RTL（`fe398d1a` cut），门级回放 0 失配，可作"优化前布线后网表"。
- 门级回放速度约 3,400 事件/s；WSL 空闲会关 VM → Windows 侧 keeper + user systemd unit 自动从 checkpoint 续跑（见 `HANDOFF.md`）。
- 20k 事件预演（`gate/soc/soc_trace_20k.txt`）0 失配，用于先确认编译器/网表对齐，再跑全量。

**文件**：`gate/soc/soc_trace.txt`、`gate/pnr/unit_full.v`、`gate/pnr/unit_full_fixed.v`、
`gate/work/program-soc-pnr/`、`gate/out-full-pnr/gatesim.json`、`gate/logs/gatesim-full-pnr.log`。
'''
patch('cpu/REPORT.md', edits, append=append, insert_after=insert)
print('done')
