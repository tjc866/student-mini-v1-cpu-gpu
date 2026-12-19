# -*- coding: utf-8 -*-
import io
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/优化最终报告-技术交底书.md'
s = io.open(p, encoding='utf-8').read()
old = '2. **Nano 在布线后网表上复现（A3.5）** 未做（需整芯片优化后网表）。'
new = '2. **A3.5 GPU** 未做（需 Vortex 整芯片网表）；CPU 已补（§C.25）。'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)

p2 = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md'
s = io.open(p2, encoding='utf-8').read()
old2 = '| 整芯片**优化后**网表 | ❌ **不存在**（我们只综合/布线了 `w8a8_mmio` 单元）|'
new2 = '| 整芯片**优化后**网表 | ⚠️ 只有 **nano 构建的优化后 SoC 网表**（`gate/pnr/unit_nano.v`，§C.25，非签核）；**1000 题固件的优化后整芯片网表没有**（只综合/布线了 `w8a8_mmio` 单元）|'
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, new2)
old3 = '1. **整芯片\u201c优化后\u201d网表** \u2190 要重综合整颗 SoC（LiteX + VexRiscv + LiteDRAM + w8a8）；作者的 ORFS 流程不在包里'
new3 = '1. **整芯片\u201c优化后\u201d网表（1000 题固件）** \u2190 要重综合整颗 SoC（LiteX + VexRiscv + LiteDRAM + w8a8）；nano 构建的优化后 SoC 网表已做（§C.25）；作者的 ORFS 流程不在包里'
assert s.count(old3) == 1, s.count(old3)
s = s.replace(old3, new3)
io.open(p2, 'w', encoding='utf-8').write(s)
print('ok')
