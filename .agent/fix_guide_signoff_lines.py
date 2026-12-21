from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/make_presentation_guide_docx.py')
t = p.read_text(encoding='utf-8')
n = 0
old1 = 'P(\'"另外我还做了签核：时序（Setup、Hold 都是正的）、DRC 0 违规、天线 0 违规。"\')'
new1 = 'P(\'"另外我还做了签核：CPU 的时序裕量是正的（Setup +1.11 ns、Hold +0.27 ns）、DRC 0、天线 0；GPU 天线修复后 Setup +0.55、DRC 0、天线 0，hold 还在收尾。"\')'
if old1 in t:
    t = t.replace(old1, new1, 1); n += 1
else:
    print('MISS1')
old2 = 'NUM(\'"签核：时序裕量为正、DRC 0、天线 0；没做的是整芯片那一级，报告里写明了。"\')'
new2 = 'NUM(\'"签核：CPU 时序裕量为正、DRC 0、天线 0；没做的是整芯片那一级，报告里写明了。"\')'
if old2 in t:
    t = t.replace(old2, new2, 1); n += 1
else:
    print('MISS2')
p.write_text(t, encoding='utf-8')
print('updated', n)
