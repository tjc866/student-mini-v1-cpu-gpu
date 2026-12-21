from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
n = 0
t2 = t.replace("INT8/INT16 输入 → **INT32 点积** → Q5.11 分数 → Q1.15 概率 → BF16", "INT8 输入 → **INT32 点积** → Q5.11 分数 → Q1.15 指数 → BF16")
if t2 != t: n += 1; t = t2
t2 = t.replace("→ Q1.15 概率 → BF16 |", "→ Q1.15 指数 → BF16 |")
if t2 != t: n += 1; t = t2
p.write_text(t, encoding='utf-8')
print('fixed', n)
