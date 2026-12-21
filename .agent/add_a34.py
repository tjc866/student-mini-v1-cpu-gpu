"""补 A3.4：为什么 NanoChat 这样回答（用 model-card 的真实数据）。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

new = r"""
## C.7 A3.4 讲清原因：NanoChat 为什么这样回答

**问题的答案**（12/12 冻结题逐 token 一致，`gate/logs/nano-final-12.txt`）
不是"它理解了"，而是**小模型在有限词表上的模式复现**。用模型卡
（`data/nano/model-card.json`）里的真实数据解释：

### 1. 词表决定了它能说什么

`tokenizer`：**106 个字符 + 6 个特殊 token**（PAD/BOS/USER/ASSISTANT/EOS/UNK）。
所以它只能逐字生成**训练集里出现过的汉字**。
比如回答"我无法获知实时天气。"（token 67 69 84 97 90 56 71 51 82 8 4）
就是一个字一个 token，**没有词嵌入空间，也没有推理**。

### 2. 参数量决定了它只能"记住"

`parameters.total = 11,344`，`model_shape`：1 层、hidden 16、1 head、
expert 2（active 1）、context 32、vocab 256。

分类：

| 类 | 元素数 |
|---|---:|
| embedding | 4,096 |
| lm_head | 4,096 |
| norm | 48 |
| attention | 768 |
| router | 32 |
| routed-expert FFN | 1,536 |
| shared-expert FFN | 768 |
| **合计** | **11,344** |

**11,344 个参数装不下世界知识**。它能做的是：把训练集
（`training.split_sizes`：train **718**、val 8、test 12；3000 步）
里的问答**记下来**，再按字生字。

### 3. 天气题为什么"答得对"

`training.weather_question`：`{question: "今天天气怎么样？",
present_in: {train: false, validation: false, test: true}, only_in_test: true}`。

**它训练时根本没见过的题**，却答出"我无法获知实时天气。"——
**不是它知道天气**，是训练集里有"我无法获知……"这类句子的字面模式，
它按字符概率拼出来。**这正是 A3.3（不编造）的体现**：它没有编"今天晴，25°C"。

### 4. 答不出的题会怎样

开放题"根号5等于几？"里的"根、号"**不在 106 个字符里** →
编码成 UNK（id 5）。**UNK 是它没学过的输入** → 输出不可信。
按 A3.2 的标准，**如实说不知道** 才是合理回答。

**我们的态度**：**没有测过开放问题**（只跑了 12 个冻结题），
所以这一项目前是 **0 分**（见"未完成"清单）。
"""
if "C.7 A3.4 讲清原因" not in t:
    t = t + new
p.write_text(t, encoding="utf-8")
print("已补 C.7（A3.4 讲清原因）")
