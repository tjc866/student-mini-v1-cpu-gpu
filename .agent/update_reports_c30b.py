# -*- coding: utf-8 -*-
# §C.30: record the P&R probe result (floorplan+place+2x global_route, nangate45, RAM blackboxes removed).
import io
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
p = ROOT + 'cpu/REPORT.md'
s = io.open(p, encoding='utf-8').read()
add = '''
### C.30.1 P&R 探针：整颗 Vortex 的布局布线能不能跑？能（2026-12-20 14:41–16:38）

先更正 C.30 里"没有 P&R 流程、规模 8.5× 会挂"的悲观判断：**实测跑通了**（nangate45 库、RAM 黑盒先拿掉）。

| 步骤 | 结果 |
|---|---|
| 读网表进 OpenROAD | 报 `ORD-2013`：**41 个 `$paramod$…\\VX_sp/dp_ram_asic` 没有 LEF master**（参数化黑盒）→ 首轮用"拿掉 41 个 RAM 实例"的网表 `gate/pnr/vortex_noram.v`（131 MB）只测布局布线能力 |
| floorplan | die 1500×1500 µm、`global_placement -density 0.55`、`detailed_placement` → **~6 分钟**；47% 利用率、面积 1,049,508 µm² |
| global_route（`-congestion_iterations 5 -allow_congestion`）| **两轮各 ~53 分钟，均 0 拥塞**；使用率 20.84%、总连线 **16,364,768 µm**、过孔 3,808,598、3D 使用 15,835,660 |
| 输出 | `gate/pnr/vortex_probe_routed.v`（124 MB）、`vortex_probe_routed.def`（103 MB）|
| 资源 | 全程 **~1 小时 56 分**、峰值内存 ~5.6 GB（WSL 7.8 GB 内）|

**结论**：整颗 Vortex 的 floorplan/布局/布线在这台机器上**可行（一轮 ~2 小时）**——之前"P&R 会挂"的担心不成立。
**还差**：41 个参数化 RAM 黑盒的**宏模型**（5 种类型，LEF+LIB）才能出带存储器的整颗网表；之后是 gatesim 编译（1.1M cells）与回放（NanoChat 15.6M 周期 / 1000 题 31.7M 周期）。

**证据**：`gate/logs/vortex-pnr-probe2.log`、`gate/logs/vortex-pnr-route.log`、`gate/pnr/vortex_pnr_probe.tcl`、`gate/pnr/vortex_pnr_route.tcl`、`gate/pnr/vortex_noram.v`、`gate/pnr/vortex_probe_routed.{v,def}`。
'''
if 'C.30.1 P&R 探针' not in s:
    s = s.rstrip('\n') + '\n' + add
    io.open(p, 'w', encoding='utf-8').write(s)
    print('C.30.1 appended')
else:
    print('already')

p2 = ROOT + '优化最终报告-技术交底书.md'
s2 = io.open(p2, encoding='utf-8').read()
old = '但没有 P&R 流程 → 布线后网表不做，§C.30）'
new = '但没有 P&R 流程 → 布线后网表不做，§C.30；**后续 P&R 探针已跑通**：1500×1500 µm floorplan、1.1M cells 布局 ~6 分钟、两轮 global_route 各 ~53 分钟且 **0 拥塞**（RAM 黑盒先拿掉，§C.30.1）→ 只剩 41 个参数化 RAM 宏模型）'
if old in s2:
    s2 = s2.replace(old, new)
    io.open(p2, 'w', encoding='utf-8').write(s2)
    print('交底书 updated')
else:
    # try the earlier variant
    old2 = '但没有 P&R 流程 → 布线后网表不做，§C.30）\n'
    print('交底书 key not found; has C.30 mention:', '§C.30' in s2)
