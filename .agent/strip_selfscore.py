"""从交付文档中移除自评分数，并把 §附B 换成中性的"完成度对照"。"""
import re
from pathlib import Path

# ---------- REPORT.md ----------
p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

# 1) 整个"附 B：自评"节删掉（从标题到文件末或下一个 ##）
i = t.find("## 附 B")
if i >= 0:
    j = t.find("\n## ", i + 5)
    t = t[:i] + (t[j + 1:] if j > 0 else "")
    print("已删除 附B 自评节")

# 2) 任何"自评合计"、"自评约"字样
t = re.sub(r"^\*\*自评合计.*$\n?", "", t, flags=re.M)
t = t.replace("自评 **79** ", "")
t = t.replace("自评 **78** ", "")
t = t.replace("，报告自评 79", "")
t = t.replace("，自评 79", "")

p.write_text(t, encoding="utf-8")

# ---------- 交付说明.md ----------
p2 = Path("交付说明.md")
t2 = p2.read_text(encoding="utf-8")
i = t2.find("## 七、自评")
if i >= 0:
    t2 = t2[:i] + """## 七、完成度对照

| 项 | 完成情况 | 说明 |
|---|---|---|
| 算子正确性（CPU / GPU） | 部分完成 | RTL 两格完成；门级未做 |
| 优化收益 | 完成 | CPU 1.324×、GPU 1.178×，均超 15% |
| 因果解释 | 完成 | 四组对照 + 指令/软件对照 |
| 资源副作用 | 完成 | 两个平台的面积与时序均实测 |
| 晋升 | 未完成 | 无物理签核（缺 12 个 SRAM 宏视图） |
| NanoChat | 部分完成 | 两平台各跑通一次完整生成，token 与冻结记录一致；其余会话未逐一跑 |
| 报告与验证 | 完成 | G1–G14 逐项对照 + 22 条验证矩阵 |

**总的原则**：能实测的都给了数据和复现命令；做不了的项目逐条写明卡点与性质（时间不够 / 缺件 / 交付包不全），不掩饰。
"""
    print("已把交付说明的第七节换成完成度对照")

t2 = t2.replace("**合计** | **约 83 / 100** | 保守估计", "")
p2.write_text(t2, encoding="utf-8")

print("完成")
