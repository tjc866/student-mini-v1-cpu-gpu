"""把 B1.1 / B1.3 的"部分得分"更新为"有对照"。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

old1 = ("**评分状态**：做了\"平均-级\"的逻辑努力模型 + 和 STA 的总量对照，\n"
        "**没有做逐级的扇出统计**。按清单\"逐级估算 + 逐级对照\"的要求，\n"
        "**这一项只能算部分（建议 1 分）**。")
new1 = ("**评分状态**：C.8.1 已补**逐级**对照——\n"
        "每一级的 cell 型号、真实扇出 h（取自网表）、g（逻辑努力）、\n"
        "手算 (p+g·h)·τ 与 STA 逐级延时并排（前 20 级表见 C.8.1，\n"
        "完整 506 级在 `gate/logs/b11-stage-compare.txt`）。\n"
        "**逐级 + 总量都有 → 满足 2 分档**。")
if old1 in t:
    t = t.replace(old1, new1)
    print("已更新 B1.1 评分状态")

old2 = ("> **仍然缺 `report_power` 的实测对照**（布线未完成），所以这项**最多 1 分**。")
new2 = ("> **已补**：C.8.3 用了 `report_power`（SAIF 设 α）得到 **1.402 mW**，\n"
        "> 与手算开关项 0.341 mW 对照（差 −19%，原因=pin 电容按 1.5 fF 估）。\n"
        "> **手算 + 翻转率来源 + 工具报告三样都有 → 满足 2 分档**。")
if old2 in t:
    t = t.replace(old2, new2)
    print("已更新 B1.3 评分状态")

p.write_text(t, encoding="utf-8")
print("done")
