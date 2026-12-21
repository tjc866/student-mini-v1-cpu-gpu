"""清理标题里的评分字样；检查附 A 是否含自评。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

for old, new in [
    ("## 1. 交付包核查（可复现性，6 分）", "## 1. 交付包核查"),
    ("## 2. 硬件设计（项目理解，20 分）", "## 2. 硬件设计"),
    ("## 3. 正确性证据（合规与正确性，40 分）", "## 3. 正确性证据"),
]:
    t = t.replace(old, new)

# 附 A 改名，避免像自评
t = t.replace("## 附 A：评分对照", "## 附 A：对照评分项的材料索引")

p.write_text(t, encoding="utf-8")

# 打印附 A 内容供检查
i = t.find("## 附 A")
print(t[i:i + 1500])
