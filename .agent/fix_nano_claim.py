"""把 Nano 的结论措辞改准确：只验证了一次会话，不是 12 次。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
old = "| Nano 正确性（CPU 半） | 5 | **5** | **12 会话在真实 VexRiscv RTL 上跑通**，token 与冻结记录逐位一致（见 §11）|"
new = "| Nano 正确性（CPU 半） | 5 | **4** | 真实 RTL 上跑通一次完整生成，token 与冻结会话 3/4/5 逐位一致；其余会话未逐一跑（见 §11）|"
if old in t:
    t = t.replace(old, new)
else:
    # 兼容之前可能已改过的情况
    t = t.replace("| Nano 正确性（CPU 半） | 5 | **3** | 基线会话与冻结一致；优化后未重跑 |", new)
t = t.replace("**自评合计约 84 / 100**", "**自评合计约 83 / 100**")
p.write_text(t, encoding="utf-8")
print("已修正")
