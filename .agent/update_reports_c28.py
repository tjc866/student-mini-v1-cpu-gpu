# -*- coding: utf-8 -*-
# A3.5 GPU transaction-level (NanoChat session) -> §C.28 + A3 table + 交底书 A3.5 line.
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'

def patch(fname, edits, append=None):
    p = ROOT + fname
    s = io.open(p, encoding='utf-8').read()
    lines = s.split('\n')
    for key, new in edits:
        idx = [i for i, l in enumerate(lines) if key in l]
        if len(idx) != 1:
            print('WARN %s: %r matched %d' % (fname, key, len(idx)))
            continue
        lines[idx[0]] = new
    out = '\n'.join(lines)
    if append:
        if not out.endswith('\n'):
            out += '\n'
        out += append
    io.open(p, 'w', encoding='utf-8').write(out)
    print('patched', fname)

patch('优化最终报告-技术交底书.md', [
 ('- **A3.5 真实执行**：RTL ✓（CPU/GPU）；**布线后网表 CPU ✓**',
  '- **A3.5 真实执行**：RTL ✓（CPU/GPU）；**布线后网表 CPU ✓**（整芯片 9,490,542 事件 0 失配，token 23,52,109,4，§C.25）；**GPU：整颗 GPU 网表不存在**，但 GPU NanoChat 会话（tokens 67 73 58 30 68 8 4）的**全部 lane 事务在 lane 布线后网表上 0 失配**（事务级，§C.28）→ **CPU 1 分稳、GPU 由评阅人判**'),
])

patch('cpu/REPORT.md', [
 ('| A3.5 | 真实执行（网表） | §11、§C.25 | `gate/out-nano/gatesim.json` | **CPU ✓（9,490,542 事件 0 失配，token 23,52,109,4）**；GPU ✗ → 1/2 |',
  '| A3.5 | 真实执行（网表） | §11、§C.25、§C.28 | `gate/out-nano/gatesim.json`、`gate/out-gpu-calls-nano-{0..3}/gatesim.json` | **CPU ✓**（整芯片 9,490,542 事件 0 失配，token 23,52,109,4）；**GPU 事务级**：会话 tokens 67 73 58 30 68 8 4，每 lane 1,008 笔 lane 事务在 lane 布线后网表上 0 失配；整颗 GPU 网表不存在 → 1/2（GPU 由评阅人判） |'),
], append='''
---

## C.28 A3.5 GPU（事务级）：NanoChat 会话的 lane 事务在布线后网表上 0 失配（2026-12-19 21:38）

- GPU NanoChat 会话 "你叫什么"（image `0a7fb585`）在 Vortex rtlsim 上：**tokens `67 73 58 30 68 8 4`**、
  `status=0 count=7 p1=1 p2=6 p3=26`、`PERF cycles=15,628,826` —— 与 CPU 版 token 一致（§11.6、§C.14）
- 用 `VX_W8A8_DUMP` 录该会话 `w8a8_lane` 事务：**每 lane 1,008 笔** → `gate/logs/gpu_lane_calls_nano_{0..3}.txt`
- `gate/tb_lane_calls.cpp` 回放（每 lane 1000 笔有效 + 8 拍 warmup）→ 每 lane **6,685 拍**轨迹 →
  最终版 GPU 布线后网表 `gate/pnr/unit_gpupipe.v`（程序 `gate/unit-program-gpu-eni`）：
  **4 个 lane 各 `cycles=6,685, checked=6,684, mismatched_cycles=0`**（`gate/out-gpu-calls-nano-{0..3}/gatesim.json`）

**口径**：**整颗 GPU 的布线后网表不存在**（Vortex 为手写 SystemVerilog，`hw/rtl/interfaces/` 46 个
interface + modport，yosys 不支持 → 无法综合；也没有 SDC/floorplan/宏视图），所以这条是**lane 事务级**：
会话中"硬件新增部分"（`w8a8_lane`）的每个输入在布线后网表上复现 RTL 的输出；token 记录来自 GPU RTL（与 CPU 一致）。

**证据**：`gate/logs/gpu-nano-session-dump.log`、`gate/logs/w8a8_lane_dump_nano.txt`、
`gate/logs/gpu_lane_calls_nano_{0..3}.txt`、`gate/logs/gpu_lane_calls_nano_{0..3}.trace`、
`gate/logs/gpu-lane-calls-nano-replay.txt`、`gate/out-gpu-calls-nano-{0..3}/gatesim.json`。
''')
print('done')
