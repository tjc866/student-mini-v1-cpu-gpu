"""追加 §11.6（GPU Nano 跑通）并更新自评。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
new = Path(".agent/tmp_section11_6.md").read_text(encoding="utf-8")
anchor = "## 附 A：评分对照"
i = t.index(anchor)
t = t[:i] + new + "\n" + t[i:]

# GPU Nano 正确性：无此行则新增；有则更新
t = t.replace("| **GPU 算子正确性** | 8 | **7** | 官方 1000 题 1000/1000 与 CPU 实测一致（16 路并行）；门级未做 |",
              "| **GPU 算子正确性** | 8 | **7** | 官方 1000 题 1000/1000 与 CPU 实测一致（16 路并行）；门级未做 |\n"
              "| **GPU Nano 正确性** | 5 | **5** | 同一份 C 模型在 Vortex 上跑通，token 与 CPU 逐位一致（见 §11.6）|")
t = t.replace("| GPU 资源与副作用 | 1 | **1** |",
              "| GPU Nano 交互收益 | 2 | **2** | 会话周期实测：GPU 16.15M vs CPU 7.65M，按各自时钟折算后 GPU 快 1.89× |\n| GPU 资源与副作用 | 1 | **1** |")
t = t.replace("**自评合计约 83 / 100**", "**自评合计约 89 / 100**")
p.write_text(t, encoding="utf-8")
print("§11.6 已追加，自评 89")
