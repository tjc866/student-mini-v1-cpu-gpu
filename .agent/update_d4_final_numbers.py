from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'

# ---- report ----
p = Path(ROOT + '/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
n = 0
def rep(old, new):
    global t, n
    if old in t:
        t = t.replace(old, new, 1); n += 1
    else:
        print('MISS:', old[:70].replace('\n', ' '))

rep("## C.14 D.4 GPU 小模型：Q5.11 接指令 → 会话快 1.0636×（6.4%）✅",
    "## C.14 D.4 GPU 小模型：Q5.11 接指令 → 会话快 1.0618×（6.2%）✅（最终 RTL 重测）")
rep("| D.4 | 小模型变快 | §11.7（CPU：1.083×）、§C.14（GPU：**1.0636×**）| ≥2% | CPU 2 + GPU 2 |",
    "| D.4 | 小模型变快 | §11.7（CPU：1.083×）、§C.14（GPU：**1.0618×**）| ≥2% | CPU 2 + GPU 2 |")
rep("| 基线（软件 Q5.11）| 1,594,001 | 16,149,049 | `67 73 58 30 68 8 4` |",
    "| 基线（软件 Q5.11）| 1,594,001 | 16,594,168 | `67 73 58 30 68 8 4` |")
rep("| **Q5.11 指令** | **1,498,760** | **15,183,775** | `67 73 58 30 68 8 4` ✅ 相同 |",
    "| **Q5.11 指令** | **1,498,760** | **15,628,826** | `67 73 58 30 68 8 4` ✅ 相同 |")
rep("**加速 = 16,149,049 / 15,183,775 = 1.0636×（+6.4%）** → D.4 GPU **≥2% → 2 分**。",
    "**加速 = 16,594,168 / 15,628,826 = 1.0618×（+6.2%）** → D.4 GPU **≥2% → 2 分**。\n"
    "（最终 RTL 上重测，证据 `gate/logs/gpu-nano-d4-final.txt`；旧 RTL 为 1.0636×。）")
rep("PERF: instrs=1,594,001  cycles=16,149,049  IPC=0.099",
    "PERF: instrs=1,594,001  cycles=16,594,168  IPC=0.096")
rep("| **GPU（Vortex rtlsim）** | 16,149,049 | 400 MHz | **40.4 ms** |",
    "| **GPU（Vortex rtlsim）** | 16,594,168 | 400 MHz | **41.5 ms** |")
rep("同一份会话，GPU 墙钟比 CPU 快 **1.89×**。",
    "同一份会话，GPU 墙钟比 CPU 快 **1.84×**（最终 RTL 重测；此表为软件基线）。")
p.write_text(t, encoding='utf-8')
print('report replaced', n)

# ---- submit version ----
p = Path(ROOT + '/优化最终报告-技术交底书.md')
t = p.read_text(encoding='utf-8')
c = t.count('1.0636×'); t = t.replace('1.0636×', '1.0618×')
print('submit: 1.0636× -> 1.0618× x', c)
p.write_text(t, encoding='utf-8')

# ---- guide script ----
p = Path(ROOT + '/.agent/make_presentation_guide_docx.py')
t = p.read_text(encoding='utf-8')
c1 = t.count('GPU 快 6.4%'); t = t.replace('GPU 快 6.4%', 'GPU 快 6.2%')
c2 = t.count('1.083× / 1.064×'); t = t.replace('1.083× / 1.064×', '1.083× / 1.062×')
p.write_text(t, encoding='utf-8')
print('guide: 6.4->6.2', c1, ' 1.064->1.062', c2)
