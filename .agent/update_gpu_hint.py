"""更新 GPU 门级线索：定位到 fp32_scale_check 比较器。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")

old = """## 关键线索

gatesim 编译报告："""
new = """## 关键线索（17:46 更新：定位到比较器）

**失配的实质**（不是时序，是数值）：

| | RTL | 门级 |
|---|---|---|
| 第 5 拍 `scale_valid` | **0**（invalid）| **1**（valid）|
| 第 5 拍 `out_status_o` | 1 | 0 |

输入 scale = `0x0183A8B5`（指数 3 ≈ 2^-124），**远小于** `SCALE_MIN = 2^-16`。
RTL 判 invalid ✓；门级判 valid ✗。

**问题在 `sources/shared/rtl/fp32_scale_check.sv` 的 32 位无符号比较器**：

```verilog
valid_o = !scale_i[31] && (scale_i[30:23] != 8'hff) &&
          (scale_i >= SCALE_MIN) && (scale_i <= SCALE_MAX);
```

### 下一步（1 小时内可验证）

**单独综合 `fp32_scale_check`**，用 `0x0183A8B5` 做输入，看门级输出是不是 0：

- 若单独也不对 → **Yosys 比较器综合问题**（改用显式 `$le`/`$ge` 实现绕过）
- 若单独是对的 → 问题在更大网表的连线（转义标识符 `\\g_reg.valid_q` 等）

### 已试方法（7 次，全部失配）

| # | 方法 | 结果 |
|---|---|---|
| 1-2 | 重做网表（新旧） | 405/405 |
| 3 | 去掉复位周期 | 400/400 |
| 4 | `--qualify` | 100/400 |
| 5 | O 行平移 | 99-100 |
| 6 | 流水线 warmup | 400/400 |
| 7 | 清洗转义标识符 | 更糟（undriven 60）|

### gatesim 编译报告（原始线索）

gatesim 编译报告："""
if "17:46 更新：定位到比较器" not in t:
    t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8")
print("已更新 HANDOFF 的 GPU 门级线索")
