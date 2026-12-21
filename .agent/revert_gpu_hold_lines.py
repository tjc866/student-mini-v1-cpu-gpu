from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
n = 0
fixes = [
    ("| 布线后 Setup WNS | **+0.9015 ns（MET）** |\n| 布线后 Hold WNS | **+0.2684 ns（MET）** |",
     "| 布线后 Setup WNS | **+0.9015 ns（MET）** |\n| 布线后 Hold WNS | **+0.0066 ns（MET）** |"),
    ("（Setup +0.9015 / Hold +0.2684 / DRC 0 / 684 拍 0 失配）",
     "（Setup +0.9015 / Hold +0.0066 / DRC 0 / 684 拍 0 失配）"),
    ("（Setup **+0.9015** / Hold **+0.2684** / DRC 0，`unit_gpupipe.v` @ 23:21）",
     "（Setup **+0.9015** / Hold **+0.0066** / DRC 0，`unit_gpupipe.v` @ 23:21）"),
]
for a, b in fixes:
    if a in t:
        t = t.replace(a, b, 1); n += 1
    else:
        print('MISS', a[:50])
p.write_text(t, encoding='utf-8')
print('reverted', n)
