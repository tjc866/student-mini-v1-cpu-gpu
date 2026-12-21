"""记录 D.4 GPU 小模型加速结果。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")
new = r"""
## C.14 D.4 GPU 小模型：Q5.11 接指令 → 会话快 1.0636×（6.4%）✅

**改动**（`vortex/tests/regression/nano/operator_scalar.c` + Makefile）：
把 `course_int32_scale_to_q5_11` 换成 w8a8 指令（`COURSE_W8A8_INSTR` 编译开关）：

```c
static inline int32_t course_hw_q511(int32_t value, uint32_t scale_bits) {
    int32_t result;
    asm volatile(".insn r 0x5B, 0, 0, %0, %1, %2"
                 : "=r"(result) : "r"(value), "r"(scale_bits));
    return result;
}
```

（`VX_alu_muldiv.sv` 用 `imm20 == 16'h05A8` 识别该指令，lane 里 `in_op_i` 接 `2'd0` = Q5.11）

**结果**（`gate/logs/gpu-nano-instr2.txt`，Vortex rtlsim）：

| 版本 | instrs | cycles | tokens |
|---|---:|---:|---|
| 基线（软件 Q5.11）| 1,594,001 | 16,149,049 | `67 73 58 30 68 8 4` |
| **Q5.11 指令** | **1,498,760** | **15,183,775** | `67 73 58 30 68 8 4` ✅ 相同 |

**加速 = 16,149,049 / 15,183,775 = 1.0636×（+6.4%）** → D.4 GPU **≥2% → 2 分**。

**未做的部分**：RQ8 没接（GPU 指令只有 Q5.11，且只能传 32 位值，RQ8 需要 48 位）。
如果 RQ8 也接上，会话会更快（CPU 侧两原语都接 = 1.083×）。
"""
if "C.14 D.4 GPU 小模型" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("已补 C.14")
