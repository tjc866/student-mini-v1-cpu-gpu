from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/make_presentation_guide_docx.py')
t = p.read_text(encoding='utf-8')
n = 0
pairs = [
    ('CPU 的时序裕量是正的（Setup +1.11 ns、Hold +0.27 ns）、DRC 0、天线 0；GPU 天线修复后 Setup +0.55、DRC 0、天线 0，hold 还在收尾。',
     'CPU 的时序裕量是正的（Setup +1.11 ns、Hold +0.27 ns）、DRC 0、天线 0；GPU 最终版 Setup +2.63 ns、Hold +0.39 ns、DRC 0、天线 0。'),
    ('en_i 的扇出太大（一个使能要驱动大约 2000 个触发器），一开始是 −21.46 ns；在 P&R 里加了 repair_design 和 repair_timing -setup 之后变成 +0.37，再修天线后是 +0.55。',
     'en_i 的扇出太大（一个使能要驱动大约 2000 个触发器），一开始是 −21.46 ns；在 P&R 里加了 repair_design 和 repair_timing -setup 之后变成 +0.37，最后修完天线和 hold 是 +2.63 / +0.39。'),
    ('再加上 4741 条逐位向量和门级回放才算真对。',
     '再加上 4741 条逐位向量和门级回放才算真对。'),
]
for a, b in pairs:
    if a in t:
        t = t.replace(a, b, 1); n += 1
    else:
        print('MISS:', a[:60])
p.write_text(t, encoding='utf-8')
print('guide replaced:', n)
