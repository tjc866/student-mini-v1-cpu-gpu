from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
changes = 0
old1 = "### 6.2c GPU：同样流程、同样结果（布线同样未完成）—— *GPU 侧仍**未**做流水线化/签核*"
new1 = "### 6.2c GPU：同样流程、同样结果（布线同样未完成）—— *2026-12-17：GPU 已流水线化并签核，见 §C.22*"
if old1 in t:
    t = t.replace(old1, new1, 1); changes += 1
old2 = "## C.22 GPU D.2：把 `w8a8_lane` 也流水线化（**进行中**）"
new2 = "## C.22 GPU D.2：把 `w8a8_lane` 也流水线化 ✅"
if old2 in t:
    t = t.replace(old2, new2, 1); changes += 1
# D.1/D.3 的 GPU 周期数：补一句流水线化后的实测
old3 = "| **GPU 加速比（指令 vs 软件）** | ✅ | **1.178×**：37,296,709 → 31,659,309 周期（−15.1%），指令数 −14.4% |"
new3 = "| **GPU 加速比（指令 vs 软件）** | ✅ | **1.178×**：37,296,709 → 31,659,309 周期（−15.1%），指令数 −14.4%（流水线化后重测：**31,686,899 周期，1.177×**，不变）|"
if old3 in t:
    t = t.replace(old3, new3, 1); changes += 1
p.write_text(t, encoding='utf-8')
print('updated', changes, 'places')
