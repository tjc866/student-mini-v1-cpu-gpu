"""重写附 A：只做"评分项 → 材料位置"的索引，不含任何分数。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
i = t.find("## 附 A")
assert i > 0

new = """## 附 A：按评分项的材料索引

| 评分项 | 材料在报告的位置 | 对应证据文件 |
|---|---|---|
| 报告与交付表达 | 全文；§7 复现步骤；`交付说明.md` | — |
| 合规与正确性（算子） | §3 正确性证据；§4 端到端；§10 验证矩阵 | `cpu/evidence/`、`gpu/evidence/` |
| 合规与正确性（Nano） | §11 | `sources/build/student-mini/native-cpu/<hash>/console.log` |
| 可复现性 | §1 交付包核查；§7 复现步骤；§10 验证矩阵 | 逐条命令都在 §10 |
| 项目理解 | §2 硬件设计；§5 代价；§6 卡点分析 | — |
| 优化收益 | §4.4（CPU 1.324×）；§9（GPU 1.178×） | `cpu/evidence/run-optimized-v2/`、`gpu/evidence/ops-*` |
| 因果解释 | §4.5（三处 bug）；§4.6（四组消融对照）；§5.2（除法是唯一瓶颈） | 同上 |
| 资源与副作用 | §5.1 面积；§5.2 时序 | `gate/logs/` |
| 晋升 | §6.2、§8 说明为何未做 | `gate/logs/sta-block.log` |
| 门级 | §6.1 说明做到哪一步、卡在哪 | `gate/logs/gatesim-*.log` |

## 附 B：名词与口径

| 名词 | 含义 |
|---|---|
| Q5.11 | 带 11 位小数的定点格式；输出 = `value × scale × 2048`，饱和到 int16 |
| RQ8 | 64 位 Q22 定点重量化到 int8，带就近舍偶与饱和 |
| 冻结记录 | 交付包 `data/records/*.jsonl`，作为位级对照的基准 |
| WNS / TNS | 最差裕量 / 总负裕量，单位为 ns |
| 综合级 STA | 理想时钟、无布线寄生的时序分析，不等于布线后签核 |
| 墙钟时间 | 周期数 ÷ 时钟频率；与仿真器墙钟无关 |
"""

t = t[:i] + new
p.write_text(t, encoding="utf-8")
print("附 A / 附 B 已重写")
