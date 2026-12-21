"""打磨：§0 补 Nano 成果；§10 增加 Nano 证据行并修正条数。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

# --- §0：把 Nano 成果写进开头结论 ---
old = """**门级与物理未做**，原因见第 6 节。"""
new = """**NanoChat 两个平台都跑通**：同一份自回归模型（19 张量、1 层、词表 256）
在真实 VexRiscv RTL 与 Vortex 上各跑一次完整生成，7 个 token 与冻结记录逐位一致，
GPU 墙钟比 CPU 快 1.89×（见第 11 节）。

**门级与物理未做**，原因见第 6 节。"""
if old in t:
    t = t.replace(old, new)

# --- §10：补 Nano 证据行 ---
anchor = "### 10.4 一句话总结这 22 条"
if anchor in t:
    nano_rows = """### 10.4 NanoChat 侧

| # | 结论 | 证据文件 | 复现命令 |
|---|---|---|---|
| N1 | CPU 真实 RTL 跑通完整生成，token 与冻结会话 3/4/5 逐位一致 | `sources/build/student-mini/native-cpu/<hash>/console.log` | 见 §11.5 |
| N2 | GPU（Vortex）跑通，token 与 CPU 逐位相同 | `build/tests/regression/nano/` 运行输出 | `bash gpu/…`（见 §11.6） |
| N3 | 算子调用次数两平台一致（p1=1 / p2=6 / p3=26） | 同上 | 同上 |
| N4 | 会话周期：CPU 7.65M @100MHz、GPU 16.15M @400MHz | 同上 | 同上 |

### 10.5 一句话总结这 26 条"""
    t = t.replace(anchor, nano_rows)
    t = t.replace("- **能重跑的：22 条全部能**（命令都在表里）",
                  "- **能重跑的：26 条全部能**（命令都在表里）")
    t = t.replace("- **结论为“通过”的：17 条**", "- **结论为“通过”的：21 条**")

p.write_text(t, encoding="utf-8")
print("§0 与 §10 已打磨")
