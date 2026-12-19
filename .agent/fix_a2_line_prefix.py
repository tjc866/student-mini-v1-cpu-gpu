# -*- coding: utf-8 -*-
# Restore the "四处测试 ... ｜优化后布线后网表 ✓（单元）｜" prefix that was accidentally
# dropped from the A2 four-place line in 优化最终报告-技术交底书.md.
import io
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/优化最终报告-技术交底书.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
prefix = ('**四处测试**：优化前 RTL ✓（1000/1000）｜优化后 RTL ✓（1000/1000）｜'
          '**优化后布线后网表 ✓**（`w8a8_mmio` 单元 4741 向量 / 208,604 拍门级回放 0 失配；'
          'GPU `w8a8_lane` 布线后 684 拍 0 失配）｜')
hit = 0
for i, l in enumerate(lines):
    if l.startswith('**优化前布线后网表 ✓**（整芯片 SoC 级：') and '四处测试' not in l:
        lines[i] = prefix + l
        hit += 1
print('fixed lines', hit)
io.open(p, 'w', encoding='utf-8').write('\n'.join(lines))
