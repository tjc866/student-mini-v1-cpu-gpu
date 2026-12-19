# -*- coding: utf-8 -*-
# A3.2 CPU open questions on the CPU RTL (12/12) -> §C.29 + A3.2 rows + 交底书.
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
 ('- A3.2 开放问题：验证集 8 题 + 词表外问题',
  '- A3.2 开放问题：验证集 8 题 + 词表外问题（**CPU RTL 12/12** + **GPU RTL 12/12**，token 与 C 参考一致：`gate/logs/cpu-nano-open-compare.txt`、`gate/logs/gpu-nano-open-compare.txt`）'),
])

patch('cpu/REPORT.md', [
 ('| A3.2 | 开放问题 | §C.9、§C.25 | `gate/logs/`、`gate/logs/gpu-nano-open-compare.txt` | CPU（C 模型）8+4；**GPU 8+4 与 C 模型一致** |',
  '| A3.2 | 开放问题 | §C.9、§C.25、§C.29 | `gate/logs/cpu-nano-open-compare.txt`、`gate/logs/gpu-nano-open-compare.txt` | **CPU RTL 12/12**（8 验证 + 4 词表外，token 与 C 参考一致）；**GPU RTL 12/12** 一致 |'),
 ('> 限制：这两组结果来自 **C 参考模型（host）**，不是 RTL/网表；',
  '> **2026-12-20 补**：同一批 12 个问题也在 **CPU 真实 RTL**（`native-cpu` harness，VexRiscv_Full_4k SoC）上逐个跑完：**12/12 token 与 C 参考逐个一致**（`gate/logs/cpu-nano-open-compare.txt`；每题 console 在 `sources/build/student-mini/native-cpu/<hash>/console.log`，§C.29）。\n> 早先的限制（C 参考模型，host）：'),
], append='''
---

## C.29 A3.2 补：开放问题在 CPU RTL 上 12/12 一致（2026-12-20 01:30）

**做什么**：A3.2 的"开放问题"（8 个验证集问题 + 4 个词表外问题）原来只有 **C 参考模型（host）** 的结果；
这条用同一批问题的手工 image（`gate/logs/nano-q/q{0..11}/`，由基准 image 改 `user.utf8` + `prompt.tokens.u32` 段，同 §C.27）
在 **CPU NanoChat RTL**（`sources/scripts/run_student_mini_native_cpu.py`：LiteX + VexRiscv_Full_4k SoC，image 烘进内存）上逐个跑完。

| 项 | 结果 |
|---|---|
| 12 题（8 验证 + 4 词表外）| **CPU RTL 12/12 完成**（`STUDENT_NATIVE_CPU_COMPLETE`），token 与 C 参考**逐个一致** |
| 例子：q0 你好朋友呀 / q1 午安 | `23 52 109 4`（与 C 参考一致）|
| q2/q3 请说你的名字 / 能介绍你吗 | `67 73 58 30 68 8 4` ✓ |
| q4/q5 这会儿天气如何 / 此刻天气怎样 | `67 69 84 97 90 56 71 51 82 8 4` ✓ |
| q6/q7 请计算1加1 / 告诉我一加一 | `92 16 15 8 4` ✓ |
| q8–q11 根号5等于几？/ 根号5 / 今天股市怎么样？/ 你是谁发明的？ | `67 69 84 97 90 56 71 51 82 8 4` ✓（词表外 → UNK → 同一条"无法获知实时天气"）|

运行方式（已记 HANDOFF）：`PATH=sources/.venv/bin:$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH`，
`sources/.venv/bin/python3 sources/scripts/run_student_mini_native_cpu.py --image-dir gate/logs/nano-q/qN`
（每题 ~18 min：整颗 SoC 重建 + RTL 仿真；12 题串行约 3 h）。

**证据**：`gate/logs/cpu-nano-open-compare.txt`（12/12 PASS）、`gate/logs/cpu-nano-open-questions.txt`、
`gate/logs/cpu-nano-q{0..11}.log`、每题 `sources/build/student-mini/native-cpu/<hash>/console.log`。
GPU 侧同 12 题已在 RTL 上 12/12（`gate/logs/gpu-nano-open-compare.txt`，§C.25）。
''')
print('done')
