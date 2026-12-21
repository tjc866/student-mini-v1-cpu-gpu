"""把答辩讲稿的"没做完的"一节替换成最新版。"""
from pathlib import Path

p = Path("cpu/答辩讲稿.md")
t = p.read_text(encoding="utf-8")
start = t.index("## 4:20–5:00")
end = t.index("# 演示脚本")
new = Path(".agent/tmp_defense.md").read_text(encoding="utf-8")
p.write_text(t[:start] + new + "\n" + t[end:], encoding="utf-8")
print("答辩讲稿已更新")
