"""把 REPORT.md 的 §6 替换成新的详细版本。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
i = t.index("## 6. 门级")
j = t.index("## 7. 复现步骤")
new = Path(".agent/tmp_section6.md").read_text(encoding="utf-8")
p.write_text(t[:i] + new + "\n" + t[j:], encoding="utf-8")
print("§6 已替换")
