"""把一键脚本写进报告的复现步骤。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
old = "## 7. 复现步骤"
i = t.find(old)
if i > 0 and "verify_all.sh" not in t[i:i+4000]:
    t = t[:i] + old + "\n\n**一键：**\n\n```bash\nbash verify_all.sh\n```\n\n（依次跑：金标 C↔Python、RTL 单元、MMIO、总线分流、固件回退、MANIFEST 完整性）\n\n" + t[i+len(old):]
    p.write_text(t, encoding="utf-8")
    print("已加一键脚本说明")
else:
    print("已存在或未找到锚点")
