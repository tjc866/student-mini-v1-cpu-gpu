"""把验证矩阵 §10 追加到 REPORT.md（在附 A 之前）。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
new = Path(".agent/tmp_section10.md").read_text(encoding="utf-8")
anchor = "## 附 A：评分对照"
i = t.index(anchor)
p.write_text(t[:i] + new + "\n" + t[i:], encoding="utf-8")
print("§10 已插入")
