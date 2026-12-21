from pathlib import Path
n = 0

# ---- main report ----
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
def rep(t, old, new):
    global n
    if old in t:
        n += 1
        return t.replace(old, new)
    print('MISS:', old[:70])
    return t

t = rep(t,
    "| G6 Setup | WNS≥0，真实 SPEF | ✅ 单元级 +1.1083（CPU）/ **+0.5506**（GPU，天线修复版）| — |",
    "| G6 Setup | WNS≥0，真实 SPEF | ✅ 单元级 +1.1083（CPU）/ **+2.6283**（GPU，最终版）| — |")
t = rep(t,
    "| G7 Hold | WNS≥0 | ✅ CPU +0.2684；GPU 天线修复版 **−0.0311**（`repair_timing -hold` 被 EST-0104 卡住，修复中）；en_i 版 +0.0061 | — |",
    "| G7 Hold | WNS≥0 | ✅ CPU +0.2684；GPU **+0.3881**（最终版）| — |")
t = rep(t,
    "**天线修复版** 布线后 **Setup +0.5506 / Hold −0.0311（修复中）/ DRC 0 / 天线 0 / 面积 154,043 µm²**（30 个 diode_2）；en_i 版 +0.3678 / +0.0061 / DRC 0；",
    "**最终版** 布线后 **Setup +2.6283 / Hold +0.3881 / DRC 0 / 天线 0 / 面积 154,065 µm²**（31 个 diode_2）；中间版 +0.5506（hold −0.0311）/ 更早 +0.3678 / +0.0061 / DRC 0；")
t = rep(t,
    "GPU：天线修复版 Setup **+0.5506** / Hold **−0.0311**（修复中）/ DRC **0** / 天线 **0**（门级 684 拍 0 失配；en_i 版 +0.3678/+0.0061）；两边 2000 题全对",
    "GPU：**最终版** Setup **+2.6283** / Hold **+0.3881** / DRC **0** / 天线 **0**（门级 684 拍 0 失配）；两边 2000 题全对")
t = rep(t,
    "| 时序（P&R）| en_i 版：Setup +0.3678 / Hold +0.0061 / DRC 0 / 面积 153,968 µm²；**天线修复版**：Setup **+0.5506** / Hold **−0.0311**（修复中）/ DRC **0** / **天线 0** / 面积 154,043 µm²（30 个 diode_2）|",
    "| 时序（P&R）| **最终版**：Setup **+2.6283** / Hold **+0.3881** / DRC **0** / **天线 0** / 面积 154,065 µm²（31 个 diode_2）；中间版 +0.5506（hold −0.0311）/ 更早 +0.3678 / +0.0061 |")
t = rep(t,
    "  GPU 天线修复版 Setup **+0.5506** / DRC 0 / 天线 0（Hold −0.0311，修复中）；en_i 版 +0.3678 / +0.0061。",
    "  GPU **最终版** Setup **+2.6283** / Hold **+0.3881** / DRC 0 / 天线 0。")
p.write_text(t, encoding='utf-8')

# ---- submit version ----
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/优化最终报告-技术交底书.md')
t = p.read_text(encoding='utf-8')
t = rep(t,
    "CPU Setup **+1.1083** / Hold **+0.2684** / DRC **0** / 天线 **0**；GPU 天线修复版 Setup **+0.5506** / DRC **0** / 天线 **0**（Hold −0.0311，`repair_timing -hold` 被 EST-0104 卡住，待修）；上一版 Setup +0.3678 / Hold +0.0061 / DRC 0",
    "CPU Setup **+1.1083** / Hold **+0.2684** / DRC **0** / 天线 **0**；GPU **最终版** Setup **+2.6283** / Hold **+0.3881** / DRC **0** / 天线 **0**（面积 154,065 µm²，31 个 diode_2）")
t = rep(t,
    "  - GPU 签核：天线修复版 Setup **+0.5506** / DRC **0** / 天线 **0**，**Hold −0.0311**（`repair_timing -hold` 被 EST-0104 卡住，待修）；\n    完成天线修复前的版本为 Setup +0.3678 / Hold +0.0061 / DRC 0（门级 684 拍 0 失配）；",
    "  - GPU 签核：**最终版** Setup **+2.6283** / Hold **+0.3881** / DRC **0** / 天线 **0**（面积 154,065 µm²，31 个 diode_2；门级 684 拍 0 失配）；")
t = rep(t,
    "3. GPU 的 **RQ8** 未接（custom 指令只传 32 位）；GPU hold 修复（被 EST-0104 卡住，待修）；GPU 门级回放已在新网表（30 个 diode）上重跑：684 拍 0 失配",
    "3. GPU 的 **RQ8** 未接（custom 指令只传 32 位）；GPU 门级回放已在最终网表（31 个 diode）上重跑：684 拍 0 失配")
t = rep(t,
    "| Hold WNS | **+0.2684 ns** | +0.0061（上一版）/ **−0.0311**（天线修复版，`repair_timing -hold` 被 EST-0104 卡住）|",
    "| Hold WNS | **+0.2684 ns** | **+0.3881 ns**（最终版）|")
t = rep(t, "| Setup WNS | **+1.1083 ns** | **+0.5506 ns** |", "| Setup WNS | **+1.1083 ns** | **+2.6283 ns** |")
t = rep(t, "| 天线 | **0**（22 个 diode_2）| **0**（30 个 diode_2）|", "| 天线 | **0**（22 个 diode_2）| **0**（31 个 diode_2）|")
t = rep(t, "| 面积 | 130,742 µm²（26%）| 154,043 µm²（26%）|", "| 面积 | 130,742 µm²（26%）| 154,065 µm²（26%）|")
t = rep(t, "| 门级回放 | 208,604 拍 0 失配 | **684 拍 0 失配**（新网表 30 个 diode）|", "| 门级回放 | 208,604 拍 0 失配 | **684 拍 0 失配**（最终网表 31 个 diode）|")
p.write_text(t, encoding='utf-8')
print('replacements:', n)
