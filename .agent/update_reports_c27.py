# -*- coding: utf-8 -*-
# Add §C.27 (GPU post-route lane netlist x 1000-question lane transactions) and update the tables.
import io, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'

def patch(fname, edits, append=None):
    p = ROOT + fname
    s = io.open(p, encoding='utf-8').read()
    lines = s.split('\n')
    for key, new in edits:
        idx = [i for i, l in enumerate(lines) if key in l]
        if len(idx) != 1:
            print('WARN %s: key %r matched %d (skip)' % (fname, key, len(idx)))
            continue
        lines[idx[0]] = new
    out = '\n'.join(lines)
    if append:
        if not out.endswith('\n'):
            out += '\n'
        out += append
    io.open(p, 'w', encoding='utf-8').write(out)
    print('patched', fname)

# 技术交底书: the four-place line (GPU part)
patch('优化最终报告-技术交底书.md', [
 ('**四处测试**：优化前 RTL ✓（1000/1000）',
  '**四处测试**：优化前 RTL ✓（1000/1000）｜优化后 RTL ✓（1000/1000）｜**优化后布线后网表 ✓**（CPU 整芯片 1000 题 §C.26；CPU `w8a8_mmio` 单元 4741 向量；GPU `w8a8_lane` 布线后网表在 1000 题全部 lane 事务上 0 失配 §C.27）｜**优化前布线后网表 ✓**（CPU 整芯片 SoC 级：优化前 RTL 45,785,760 拍的端口轨迹（109,998,624 个上升沿事件）在**自布线的 14 宏优化前整芯片布线后网表** `gate/pnr/unit_full.v`（76,355 单元 + 14 宏，面积 11,951,319 µm²，51% 利用率）上用 gatesim 回放 → `cycles=109,998,624, checked_cycles=109,998,624, mismatched_cycles=0, races=0`；证据 `gate/out-full-pnr/gatesim.json`、`gate/work/program-soc-pnr/`）'),
])

# cpu/REPORT.md: A2 coefficient row + C.20 row + append C.27
patch('cpu/REPORT.md', [
 ('| **A2 系数（四处）** | §C.15、§C.21、§C.20、§C.24、§C.26 |',
  '| **A2 系数（四处）** | §C.15、§C.21、§C.20、§C.24、§C.26、§C.27 | 优化前 RTL ✓｜优化后 RTL ✓｜**优化后布线后网表 ✓**（CPU 整芯片 1000 题，100,845,160 事件 0 失配，§C.26；CPU 算子单元 4741 向量；**GPU `w8a8_lane` 布线后网表在 1000 题全部 lane 事务上 0 失配，§C.27**）｜**优化前布线后网表 ✓**（CPU 整芯片 109,998,624 事件 0 失配） | 系数 ×1.00 |'),
 ('| **优化后 布线后网表** | ✅ **整芯片 1000 题**：优化后 SoC 布线后网表 `gate/pnr/unit_opt.v` 上 gatesim 回放 `cycles=100845160 checked_cycles=100845160 mismatched_cycles=0 races=0` 0 失配（§C.26）；另有 `w8a8_mmio` 单元 4741 向量 0 失配 |',
  '| **优化后 布线后网表** | ✅ **整芯片 1000 题（CPU）**：`gate/pnr/unit_opt.v` 上 gatesim 回放 `cycles=100845160 checked_cycles=100845160 mismatched_cycles=0`（§C.26）；另有 CPU `w8a8_mmio` 单元 4741 向量 0 失配；**GPU `w8a8_lane` 布线后网表在 1000 题全部 lane 事务（每 lane 17,660 笔）上 0 失配（§C.27）** |'),
], append='''
---

## C.27 A2 补齐：GPU 布线后网表 × 1000 题全部 lane 事务（2026-12-19 20:51）

**做什么**：A2 的"优化后布线后网表"在 GPU 侧原来只有 `w8a8_lane` 单元的 4741 向量 / 684 拍；
这条把它扩到 **官方 1000 题负载的全部 Q5.11 lane 事务**（仍是 lane 单元级，不是整颗 GPU 网表）。

| 项 | 内容 |
|---|---|
| GPU RTL 1000 题 | Vortex rtlsim 跑 `w8a8ops -w`：`PERF cycles=31,686,899`、`DONE 1000 cases`（1000/1000 一致，见 §9/§C.22）|
| lane 端口 dump | 在 `VX_alu_muldiv.sv` 的 `g_w8a8_lane` 加 `VX_W8A8_DUMP`（仅该宏定义时编译）：记录每笔 `in_valid_i` 的 (value, scale) → `gate/logs/w8a8_lane_dump_1000.txt`（2.8 MB）|
| 事务清单 | **每 lane 17,660 笔**（4 lane 共 70,640）→ `gate/logs/gpu_lane_calls_{0..3}.txt` |
| RTL 回放 | `gate/tb_lane_calls.cpp`（与 `tb_lane.cpp` 同节奏）在 lane RTL 上回放（`w8a8_lane.sv` + `*_pipe.sv`）→ 每 lane **117,694 拍**轨迹 `gate/logs/gpu_lane_calls_{0..3}.trace` |
| 网表回放 | **最终版 GPU 布线后网表** `gate/pnr/unit_gpupipe.v`（`w8a8_lane`，Setup **+2.6283** / Hold **+0.3881** / DRC 0 / 天线 0，§C.22）的 gatesim 程序 `gate/unit-program-gpu-eni`：4 个 lane 各 `cycles=117,694, checked=117,693, mismatched_cycles=0`（`--check-from 1`，第 0 拍为时钟沿前复位态）|

**证据**：`gate/logs/gpu-lane-calls-replay.txt`、`gate/out-gpu-calls-{0..3}/gatesim.json`、
`gate/logs/w8a8_lane_dump_1000.txt`、`gate/logs/gpu_lane_calls_{0..3}.txt`、
`gate/unit-tb-gpu/rtl_dump_calls_{0..3}.txt`、`gate/unit-tb-gpu/dump2trace_gpu.py`。

**口径**：GPU 的**整芯片**布线后网表仍不存在（Vortex 整芯片未综合/布线）→ 这条是 `w8a8_lane` 单元网表、
但覆盖的是 **1000 题真实负载的全部 lane 输入**（不是随机向量）；GPU 的通过率仍由 GPU RTL 1000/1000 给出。
''')
print('done')
