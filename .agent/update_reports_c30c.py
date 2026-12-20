# -*- coding: utf-8 -*-
# §C.30.2: full Vortex P&R with RAM macros finished; 交底书 update.
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
p = ROOT + 'cpu/REPORT.md'
s = io.open(p, encoding='utf-8').read()
add = '''
### C.30.2 带 RAM 宏的整颗 Vortex 布线后网表：完成（2026-12-20 18:21–20:29）

- **宏模型**：41 个 `$paramod$…\\VX_sp/dp_ram_asic` 按参数化分 5 种，各做一套最小 **LEF+LIB**
  （`gate/models/vortex_ram_macros.{lef,lib}`）：`VX_RAM_A` 78.28×70（SP 64b×16）、`VX_RAM_B` 78.28×70（DP 128b×4）、
  `VX_RAM_C` 152.19×107.8（SP 32b×4）、`VX_RAM_D` 78.47×42（SP 512b wdata×16）、`VX_RAM_E` 74.48×124.6（DP 80b×1）；引脚按网表连线宽度生成
- 网表 `gate/pnr/vortex_ramfull.v`（41 个 `$paramod$…` 重命名为 `VX_RAM_A..E`）；OpenROAD 加载成功 **MACRO_COUNT 41**、
  设计面积 **1,286,736 µm²**（含宏）
- **P&R**（`gate/pnr/vortex_ramfull_route.tcl`）：die **1600×1600**、41 宏 6×7 网格放置、`-density 0.55`；
  floorplan+place ~6 分钟；**两轮 global_route 各 1:03:05 / 1:02:50，均 0 拥塞**
  （使用率 21.88%、连线 **18,885,277 µm**、过孔 3,879,674、556,800 个 net）
- 输出：**`gate/pnr/vortex_ramfull_routed.v`（125 MB）**、`.def`（104 MB）；全程 **2 小时 08 分**
- **口径**：全局布线功能级（同 CPU 整芯片：`-allow_congestion`、未做 detailed route/CTS/STA；RAM 宏是自写近似 LEF/LIB）
- 证据：`gate/logs/vortex-ramfull-route.log`、`gate/logs/vortex-ram-probe.log`、`gate/models/vortex_ram_macros.{lef,lib}`

**下一步**：gatesim 编译这颗 1.25M-cell 网表 + 端到端回放（NanoChat 15.6M 周期 / 1000 题 31.7M 周期）—— 那一步才给 A3.5 GPU。
'''
if 'C.30.2 带 RAM 宏的整颗 Vortex' not in s:
    s = s.rstrip('\n') + '\n' + add
    io.open(p, 'w', encoding='utf-8').write(s)
    print('C.30.2 appended')
else:
    print('already')

p2 = ROOT + '优化最终报告-技术交底书.md'
s2 = io.open(p2, encoding='utf-8').read()
old = '→ 只剩 41 个参数化 RAM 宏模型）'
new = '；**RAM 宏模型已补（5 种 LEF+LIB）、整颗 Vortex 布线后网表已出**（1,286,736 µm²、2 轮 global_route 均 0 拥塞、2h08m，§C.30.2））'
if old in s2:
    s2 = s2.replace(old, new)
    io.open(p2, 'w', encoding='utf-8').write(s2)
    print('交底书 updated')
else:
    print('交底书 key not found')
