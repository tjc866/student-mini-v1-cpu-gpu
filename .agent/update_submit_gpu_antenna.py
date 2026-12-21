from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/优化最终报告-技术交底书.md')
t = p.read_text(encoding='utf-8')
n = 0
def rep(old, new):
    global t, n
    if old in t:
        t = t.replace(old, new, 1); n += 1
    else:
        print('MISS:', old[:70])

rep("（Hold −0.0311，已排 `repair_timing -hold` 重跑）", "（Hold −0.0311，`repair_timing -hold` 被 EST-0104 卡住，待修）")
rep("**Hold −0.0311** 已排 `repair_timing -hold` 重跑中；", "**Hold −0.0311**（`repair_timing -hold` 被 EST-0104 卡住，待修）；")
rep("GPU hold 修复（重跑中）；GPU 门级回放待在新网表上重跑", "GPU hold 修复（被 EST-0104 卡住，待修）；GPU 门级回放已在新网表（30 个 diode）上重跑：684 拍 0 失配")
rep("+0.0061（上一版）/ **−0.0311**（天线修复版，`repair_timing -hold` 重跑中）",
    "+0.0061（上一版）/ **−0.0311**（天线修复版，`repair_timing -hold` 被 EST-0104 卡住）")
rep("| 门级回放 | 208,604 拍 0 失配 | 684 拍 0 失配（待最终网表重跑）|",
    "| 门级回放 | 208,604 拍 0 失配 | **684 拍 0 失配**（新网表 30 个 diode）|")
rep("| 天线 | **0** | **0** |",
    "| 天线 | **0**（22 个 diode_2）| **0**（30 个 diode_2）|")
p.write_text(t, encoding='utf-8')
print('applied', n)
