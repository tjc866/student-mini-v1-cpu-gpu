"""记录 D.4 GPU 小模型对比结果。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
new = r"""
## C.13 D.4 GPU 小模型对比结果

**实测**（`gate/logs/gpu-nano-compare.txt`）：

| 版本 | instrs | cycles | p1/p2/p3 |
|---|---:|---:|---|
| 优化版（带 w8a8 指令）| 1,594,001 | **16,149,049** | 1 / 6 / 26 |
| 基线（不带 w8a8）| 1,594,001 | **16,149,049** | 1 / 6 / 26 |

**两者完全相同** → GPU 的 Nano kernel **没有调用 w8a8 指令**。

**原因**：CPU 侧给 Nano 的 kernel 接了 `COURSE_W8A8_MMIO`（`gate/logs/nano-hardware-compare.txt`），
GPU 侧只把 w8a8 指令接进了算子基准（`gpu/evidence/ops-*.txt` 的 1.178×），
**Nano kernel 没接**。

**结论**：D.4 的 GPU 2 分**暂时拿不到**；要拿需要把 w8a8 指令接进 GPU 的 Nano kernel
（类似 CPU 的 `COURSE_W8A8_MMIO` 改动，工作量中等）。
"""
if "C.13 D.4 GPU 小模型对比结果" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("已补 C.13")
