# -*- coding: utf-8 -*-
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
p = ROOT / '交付说明.md'
t = p.read_text()
def sub(old, new, tag):
    global t
    n = t.count(old)
    if n != 1:
        raise SystemExit('FAIL %s: %d' % (tag, n))
    t = t.replace(old, new)
sub('**仍没做**：整芯片的签核级物理（全芯片 STA/DRC/天线）、A3.5 GPU 的整颗 GPU 网表（Vortex 无整芯片网表）。详见第 5 节。',
    '**仍没做**：整芯片的签核级物理（全芯片 STA/DRC/天线）。A3.5 GPU 的**整颗 Vortex 布线后网表** 2026-12-29 已补（15,682,686 拍 0 失配，tokens 67 73 58 30 68 8 4，§C.31；口径是全局布线功能级）。详见第 5 节。', 'l20')
sub('| NanoChat 会话的网表复现（A3.5） | CPU **0 失配**（9,490,542 事件）；GPU **事务级**（每 lane 1,008 笔 0 失配） | `gate/out-nano/gatesim.json`（§C.25）、`gate/out-gpu-calls-nano-*/gatesim.json`（§C.28） |',
    '| NanoChat 会话的网表复现（A3.5） | CPU **0 失配**（9,490,542 事件）；GPU **整颗 Vortex 布线后网表 0 失配**（15,682,686 拍，tokens 67 73 58 30 68 8 4）；另有 lane 事务级 0 失配 | `gate/out-nano/gatesim.json`（§C.25）、`gate/out-syn-routed/gatesim.json`（§C.31）、`gate/out-gpu-calls-nano-*/gatesim.json`（§C.28） |', 'l37')
sub('| 2 | **A3.5 GPU 的整颗 GPU 网表** | Vortex 为手写 SystemVerilog（46 个 interface + modport），yosys 无法综合；无 SDC/floorplan/宏视图 → 只能做到 lane **事务级** |',
    '| 2 | ~~A3.5 GPU 的整颗 GPU 网表~~ **2026-12-29 已补** | 整颗 Vortex 布线后网表（§C.30.2，带 41 个 RAM 宏）+ gatesim 回放 **15,682,686 拍 0 失配**、tokens 67 73 58 30 68 8 4（§C.31）；口径是**全局布线功能级**（未做 detailed route/CTS/STA；RAM 宏为自写近似 LEF/LIB）|', 'l92')
sub('| 2 | `cpu/REPORT.md`（桌面 `REPORT-完整版.md`） | **主报告**：§0 结论、§4 端到端、§5 代价、§6 门级与物理、**§C.24–C.28**（整芯片/A3.5 补齐）、**§10 验证矩阵** |',
    '| 2 | `cpu/REPORT.md`（桌面 `REPORT-完整版.md`） | **主报告**：§0 结论、§4 端到端、§5 代价、§6 门级与物理、**§C.24–C.31**（整芯片/A3.5 补齐）、**§10 验证矩阵** |', 'l49')
p.write_text(t)
print('交付说明 updated again')
