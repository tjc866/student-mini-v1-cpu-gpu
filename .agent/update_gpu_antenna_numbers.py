from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
n = 0
def rep(old, new):
    global t, n
    if old in t:
        t = t.replace(old, new, 1); n += 1
    else:
        print('MISS:', old[:70].replace('\n', ' '))

rep("| G6 Setup | WNS≥0，真实 SPEF | ✅ 单元级 +1.1083（CPU）/ +0.3678（GPU） | — |",
    "| G6 Setup | WNS≥0，真实 SPEF | ✅ 单元级 +1.1083（CPU）/ **+0.5506**（GPU，天线修复版）| — |")
rep("| G7 Hold | WNS≥0 | ✅ 单元级 +0.2684 / +0.0061 | — |",
    "| G7 Hold | WNS≥0 | ✅ CPU +0.2684；GPU 天线修复版 **−0.0311**（`repair_timing -hold` 被 EST-0104 卡住，修复中）；en_i 版 +0.0061 | — |")

rep("2. **GPU 侧（`w8a8_lane`）已流水线化并签核**：q5_11 9 拍 / q22 19 拍对齐 19 拍；与 mul 流水同拍停（`en_i`）；布线后 **Setup +0.3678 / Hold +0.0061 / DRC 0**；4741 向量 RTL 0 失配、布线后网表门级回放 0 失配、`-w` 1000 题 **1000/1000**。详见 §C.22。",
    "2. **GPU 侧（`w8a8_lane`）已流水线化并签核**：q5_11 9 拍 / q22 19 拍对齐 19 拍；与 mul 流水同拍停（`en_i`）；"
    "**天线修复版** 布线后 **Setup +0.5506 / Hold −0.0311（修复中）/ DRC 0 / 天线 0 / 面积 154,043 µm²**（30 个 diode_2）；"
    "en_i 版 +0.3678 / +0.0061 / DRC 0；4741 向量 RTL 0 失配、布线后网表门级回放 **684 拍 0 失配**、`-w` 1000 题 **1000/1000**。详见 §C.22。")

rep("CPU：Setup **+1.1083** / Hold **+0.2684** / DRC **0**（门级 0 失配）；GPU：Setup **+0.3678** / Hold **+0.0061** / DRC **0**（4741 向量 0 失配、门级 0 失配）；两边 2000 题全对",
    "CPU：Setup **+1.1083** / Hold **+0.2684** / DRC **0** / 天线 **0**（门级 0 失配）；"
    "GPU：天线修复版 Setup **+0.5506** / Hold **−0.0311**（修复中）/ DRC **0** / 天线 **0**（门级 684 拍 0 失配；en_i 版 +0.3678/+0.0061）；两边 2000 题全对")

rep("| 时序（P&R）| Setup **+0.3678** / Hold **+0.0061** / DRC **0** / 面积 153,968 µm² |",
    "| 时序（P&R）| en_i 版：Setup +0.3678 / Hold +0.0061 / DRC 0 / 面积 153,968 µm²；"
    "**天线修复版**：Setup **+0.5506** / Hold **−0.0311**（修复中）/ DRC **0** / **天线 0** / 面积 154,043 µm²（30 个 diode_2）|")

rep("  GPU Setup **+0.3678** / Hold **+0.0061**（DRC 0）。",
    "  GPU 天线修复版 Setup **+0.5506** / DRC 0 / 天线 0（Hold −0.0311，修复中）；en_i 版 +0.3678 / +0.0061。")

p.write_text(t, encoding='utf-8')
print('applied', n)
