# -*- coding: utf-8 -*-
# Deliverable hygiene: remove self-score annotations from 优化最终报告-技术交底书.md;
# add an environment table to cpu/REPORT.md §7.
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'

p = ROOT + '优化最终报告-技术交底书.md'
s = io.open(p, encoding='utf-8').read()
reps = [
 ('## A 合规与正确（40 分）', '## A 合规与正确'),
 ('### A1 遵守 SPEC（8 分）', '### A1 遵守 SPEC'),
 ('### A2 算子算对（16 分）→ ×1.00（四处齐，其中', '### A2 算子算对（四处齐，其中'),
 ('→ **四处齐 → 系数 ×1.00**（16 × 1.0 = **16**）。', '→ **四处齐**。'),
 ('### A3 小模型答得真实（10 分 → 9）', '### A3 小模型答得真实'),
 ('→ **CPU 1 分稳、GPU 由评阅人判**', '→ **CPU 已补（整芯片）；GPU 为事务级证据**'),
 ('### A4 别人能复现（6 分 → 6）', '### A4 别人能复现'),
 ('## B 报告（20 分）', '## B 报告'),
 ('## C 理解（20 分）', '## C 理解'),
 ('## D 优化（20 分）', '## D 优化'),
 ('→ 各 3 分', ''),
 ('→ 各 2 分', ''),
 ('→ 各 1 分', ''),
]
for a, b in reps:
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('tech summary cleaned; remaining score-ish lines:')
for l in s.split('\n'):
    if ' 分' in l and ('各' in l or '×1' in l or '分稳' in l):
        print('  ', l[:100])

p2 = ROOT + 'cpu/REPORT.md'
s2 = io.open(p2, encoding='utf-8').read()
anchor = '> MANIFEST 完整性会报 **8 处不匹配**'
envtbl = ('**本机环境（实测用）**\n\n'
 '| 工具 | 版本 | 用在哪 |\n|---|---|---|\n'
 '| Verilator | 5.040（`~/tools/verilator-5.040`）| RTL 仿真（CPU 1000 题、GPU `w8a8ops`、NanoChat RTL）|\n'
 '| yosys | 0.52 | 综合（`gate/soc/*.ys`）|\n'
 '| OpenROAD | `90e29809`（`sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad`）| P&R / STA |\n'
 '| sky130hd liberty | `.volare/…/sky130_fd_sc_hd__tt_025C_1v80.lib` | 综合 / STA / 功耗 |\n'
 '| Python | `sources/.venv`（3.14，含 litex / meson / ninja）| 构建 SoC / 脚本 |\n'
 '| RISC-V 工具链 | `~/tools/riscv32-gnu-toolchain`、`~/tools/llvm-vortex` | BIOS / GPU kernel 编译 |\n'
 '| g++ | 系统 gcc | gatesim 编译 |\n\n'
 '一键：`bash verify_all.sh` → **6/6 PASS**（需上述工具在 PATH）。\n\n')
i = s2.find(anchor)
if i >= 0 and '本机环境（实测用）' not in s2:
    j = s2.find('\n', i)
    s2 = s2[:j+1] + '\n' + envtbl + s2[j+1:]
    io.open(p2, 'w', encoding='utf-8').write(s2)
    print('env table added to REPORT §7')
else:
    print('anchor not found or already added:', i)
