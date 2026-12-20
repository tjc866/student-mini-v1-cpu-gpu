# -*- coding: utf-8 -*-
# C.1 five-tier: add the RTL-level Q4.12 verification to §C.16 + the C.23 six-tier table.
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
p = ROOT + 'cpu/REPORT.md'
s = io.open(p, encoding='utf-8').read()
anchor = '**这一实验说明**：数值格式的选择会改变**舍入边界**和**饱和分布**，\n不是"换个位宽就行"。\n'
add = ('\n**2026-12-20 补：RTL 级也验证了** —— 把 `sources/shared/rtl/int32_scale_to_q5_11.sv` 的 `shift = shift - 139` 改成 `- 138`、'
       '饱和界改成 `[-16384, 16383]`，得到 Q4.12 变体（`cpu/q412_rtl/int32_scale_to_q4_12.sv`）；'
       '用同一个 4741-向量 testbench（`cpu/q412_rtl/tb_q4_12.sv`，Verilator 5.040）跑 `op=0, st=0` 的 1373 条：\n\n'
       '- RTL Q4.12 vs 精确整数参考（`.agent/q412_prep.py` 的 `q412_exact`）→ **1373 / 1373 一致**（`q412_compare.py`）\n'
       '- 与 Q5.11 golden 的关系：**非饱和区 144 对 / 24 错（全是舍入平局）、饱和 **1205** 条（Q5.11 为 0 条）** —— 与上表（Python 模型）**完全相同**\n\n'
       '→ "换格式"的 5 分档验证现在有 **Python 模型 + 真实 RTL** 两级证据。\n')
if '2026-12-20 补：RTL 级也验证了' not in s:
    assert anchor in s
    s = s.replace(anchor, anchor + add, 1)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('C.16 RTL paragraph added')
else:
    print('already present')

# C.23 six-tier table C.1 row evidence
old = '| C.1 原理 | 三个算子怎么算、格式怎么变、CPU/GPU 差别（下表）| Q4.12 换格式实验（1373 条 op=0 向量）：预测"非饱和 ≈2×、饱和变多" → 实测 24/144 平局、饱和 0→1205 | 预测 + 验证 + 适用范围（仅非饱和区）| §C.16 |'
new = '| C.1 原理 | 三个算子怎么算、格式怎么变、CPU/GPU 差别（下表）| Q4.12 换格式实验（1373 条 op=0 向量）：预测"非饱和 ≈2×、饱和变多" → 实测 24/144 平局、饱和 0→1205；**RTL 级 Q4.12 变体 1373/1373 与整数参考一致、统计完全相同** | 预测 + 验证 + 适用范围（仅非饱和区）| §C.16 |'
if old in s:
    s = io.open(p, encoding='utf-8').read()
    s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('C.23 C.1 row updated')
else:
    print('C.23 C.1 row: key not found')

p2 = ROOT + '优化最终报告-技术交底书.md'
s2 = io.open(p2, encoding='utf-8').read()
old2 = '**Q5.11→Q4.12 实验：1373 条向量，非饱和区 144 对/24 错，饱和 0→1205 条**'
new2 = '**Q5.11→Q4.12 实验：1373 条向量，非饱和区 144 对/24 错，饱和 0→1205 条（Python 模型 + RTL 变体两级验证）**'
if old2 in s2:
    s2 = s2.replace(old2, new2)
    io.open(p2, 'w', encoding='utf-8').write(s2)
    print('交底书 C.1 updated')
else:
    print('交底书 C.1: key not found')
