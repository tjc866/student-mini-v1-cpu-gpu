from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')

# 1) 旧的 D.2 段落：标注已解决
old1 = "### 补充：D.2 的现状与最接近的解法\n"
new1 = ("### 补充：D.2 的现状与最接近的解法\n\n"
        "> *(2026-12-16 更新：以下为当时状态，**已由 §C.18 解决** —— 两条算术路径都改成流水线后，"
        "布线后 Setup **+0.9357 ns**、Hold **+0.0066 ns**、DRC **0**，门级回放 0 失配。)*\n")
if old1 in t:
    t = t.replace(old1, new1, 1)
    print('updated old D.2 note')

# 2) C.12 里 C.1 的“未做” -> 已做（C.16）
old2 = "应当只有 13–24 边界题结果变化——这个实验**未做**（如实说明）。"
new2 = ("应当只有 13–24 边界题结果变化。**后来做了**：见 §C.16（Q5.11 → Q4.12 的换格式实验，"
        "1373 条 op=0 向量：Q4.12 非饱和区 144 对 / 24 错（舍入平局），饱和条数 0 → 1205）。")
if old2 in t:
    t = t.replace(old2, new2, 1)
    print('updated C.1 un-done note')

p.write_text(t, encoding='utf-8')
