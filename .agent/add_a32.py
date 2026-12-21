"""A3.2 开放问题：把验证集 8 题 + 词表外问题的运行结果写进报告。"""
import json
from pathlib import Path

root = Path(".")
val = json.loads((root / "gate/logs/nano-open-questions.json").read_text(encoding="utf-8"))
unk = json.loads((root / "gate/logs/nano-unk-questions.json").read_text(encoding="utf-8"))

p = root / "cpu/REPORT.md"
t = p.read_text(encoding="utf-8")

lines = ["\n## C.9 A3.2 开放问题（验证集 8 题 + 词表外问题）\n",
         "**来源**：`.agent/open_q_nano2.py` / `.agent/open_q_unk.py`，",
         "C 参考模型（`sources/software/student_mini_native_nano.c`，与 RTL 同一份语义），",
         "原始日志 `gate/logs/nano-open-questions.txt`、`gate/logs/nano-unk-questions.txt`。\n",
         "### 验证集 8 题（不在训练集、不在 12 道冻结题）\n",
         "| 问题 | token | 回答 |\n|---|---|---|"]
for r in val:
    toks = r.get("tokens")
    tokstr = " ".join(str(x) for x in toks) if toks else "-"
    lines.append(f"| {r['question']} | `{tokstr}` | {r['text']} |")
lines += [
    "",
    "**结论**：8/8 回答合理（问候→你好！、身份→我是小助手。、天气→我无法获知实时天气。、算术→等于二。）",
    "——**不是用同一句话应付**：4 类问题给出了 4 种不同回答。\n",
    "### 词表外的问题\n",
    "| 问题 | UNK 字符 | 回答 |\n|---|---|---|",
]
for r in unk:
    lines.append(f"| {r['question']} | {r['unk_chars']} | {r['text']} |")
lines += [
    "",
    "**结论**：词表只有 106 个字符；这些问题的字（根/号/5/股/市/发）不在其中 → 编码成 UNK。",
    "模型输出固定为“我无法获知实时天气。”——**答非所问，但没有编造事实**（A3.3 口径）。",
    "这本身也是对 106 字词表 + 11,344 参数模型的真实行为记录。\n",
    "> 限制：这两组结果来自 **C 参考模型（host）**，不是 RTL/网表；",
    "> A3.5（真实执行）要求 RTL + 布线后网表，见 C.10。\n",
]
new = "\n".join(lines)
if "C.9 A3.2 开放问题" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("已补 C.9（A3.2 开放问题）")
else:
    print("C.9 已存在")
