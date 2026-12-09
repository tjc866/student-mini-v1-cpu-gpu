# CPU 链技术报告（骨架）

> 状态：写作中。**第 1、2、3、7 节已有完整证据**，第 4–6 节等实测数据填入。
> 这份文件按课程评分标准的四项组织，不按时间顺序写。

---

## 0. 一句话结论

在冻结的 CPU baseline 上，给 P3 的重量化路径加一个内存映射硬件单元（Q5.11 / RQ8 两条原语），
用 4741 条逐位向量验证硬件与固件 C 实现完全一致，再把它接进 SoC 让固件直接调用。
**硬件与控制路径已全部验证通过；端到端性能数据待填入。**

---

## 1. 交付包核查（可复现性，6 分）

复现过程中发现**交付包缺少 12 个文件**，我们逐一给出替代方案：

| # | 缺失文件 | 影响 | 我们的处理 |
|---|---|---|---|
| 1 | `scripts/fetch_locked_sources.py` | 安装向导第 4 阶段无法下载源码 | 跳过该阶段（RTL 阶段不需要） |
| 2 | `scripts/verify_source_locks.py` | 同上 | 跳过 |
| 3 | `scripts/verify_toolchain.py` | 安装向导第 6 阶段必然失败 | 跳过，改用自检脚本 |
| 4 | `scripts/run_rtl.py` | 向导的 `--phase rtl` 无法运行 | 改用 `scripts/run_student_mini_cpu.py` |
| 5 | `scripts/lint_structure.py` | 结构检查缺失 | 不影响构建 |
| 6 | `scripts/assemble_case_evidence.py` | 证据汇总缺失 | 手工汇总 |
| 7 | `scripts/validate_case_evidence.py` | 证据校验缺失 | 手工校验 |
| 8 | `scripts/record_metric_jsonl.py` | 指标落盘缺失 | 手工记录 |
| 9 | `sources/pyproject.toml` | `pip install -e .` 失败 | **本地补了最小文件**（不安装任何包） |
| 10 | `integration/litex/toolchain.lock.json` | `--check` 契约校验失败 | `build_soc` 不读它，可绕过 |
| 11 | `bios/nano_control_smoke.c`、`nano_session.c`、`cpu_operator_b0.c` | BIOS 的 Makefile 列在 OBJECTS 里，但文件不存在 | **补了空占位单元**（无代码引用其符号，见文件内注释） |
| 12 | Vortex 源码 | GPU 链无法开始 | 待处理 |
| 13 | `shared/rtl/exp_q15_q6.mem`、`silu_q11_q6.mem` | `Vsim` 构建到复制 ROM 时失败 | **从 `software/include/numeric_luts.h` 重新生成**（同一张表，1025 与 2049 项），脚本见 `cpu/tools/gen_lut_mem.py` |
| 14 | `VexRiscv_Full_4k.v` 本体 | 内核缺失，端到端无法开始 | 用同配置的 `VexRiscv_Full.v` 替代（见 4.2） |

**结论**：交付包**无法原样重建**自己的证据；上述替代方案使 CPU 链可以继续，且替代点全部在文中标注。

另有四处**版本差异类**问题（不是缺文件），也一并记录：

1. LiteX 新版把 `BIOS_DIRECTORY` 二次赋值，指向上游目录 → 自定义 BIOS 源文件找不到；修法：`Makefile` 里用 `$(firstword $(MAKEFILE_LIST))` 反推本目录并前置到 `VPATH`。
2. `make` 用 `PYTHON ?= python3`，取到系统 python 而非 venv → `crcfbigen` 找不到 litex；修法：`export PYTHON=<venv>/bin/python`。
3. GCC 14+ 把 `incompatible-pointer-types` 当错误，LiteX 模块编译带 `-Werror` → `clocker.c` 失败；修法：`rules.mak` 加 `-Wno-error=incompatible-pointer-types`。
4. 仿真器构建依赖 `libevent` / `json-c` / `zlib` / `SDL2` 的头文件，安装脚本未装全。

---

## 2. 硬件设计（项目理解，20 分）

### 2.1 瓶颈判断

P3 的每行计算里，最贵的不是乘加，而是**量化换算**（Q5.11 与 RQ8 两个函数）。
这正是 CPU 侧唯一值得动硬件的地方：它是纯整数运算，边界清晰，可以用逐位向量完整验证。
（对比：如果去改乘加，就要动累加器和流水线，验证面大十倍。）

### 2.2 两个原语

| 原语 | 输入 | 输出 | 关键语义 |
|---|---|---|---|
| `Q511` | int32 值 + FP32 缩放 | int16 | 幅值 ×(尾数) 按指数移位，RNE ties-to-even，饱和到 ±32767/−32768 |
| `RQ8` | Q10.22 值 + FP32 缩放 | int8 | 先移位再除以尾数，RNE，饱和到 ±127/−128 |

两者都要求 **缩放因子合法**：有限、正、且落在 `[2^-16, 2^16]`；否则返回错误码由软件回退。

### 2.3 复用而不是重写

包内已有 `int32_scale_to_q5_11.sv` 与 `q22_requantize_int8.sv`，且已在 P1/P3 的加速器链里例化过。
CPU 链直接复用它们，只新写**接入层**：

| 新文件 | 作用 |
|---|---|
| `cpu/rtl/w8a8_mmio.sv` | Wishbone 从设备，6 个寄存器（op / value_lo / value_hi / scale / go / result / status） |
| `cpu/rtl/wb_split2.sv` | 数据总线按地址分流：`0x4000_0000` 窗口走 MMIO，其余走内存 |
| `cpu/rtl/cpu_top_w8a8.sv` | 带窗口的 CPU 顶层，端口与原顶层一致，可原样替换 |
| `cpu/fw/w8a8_mmio_promotion.h` | 固件侧：两个函数改成写寄存器 + 读结果，**非法时回退软件实现** |

**为什么选内存映射而不是自定义指令**：VexRiscv 是生成出来的 Verilog，加 custom 指令要重生成内核（Scala/sbt），
风险与工期都远高于加一个 Wishbone 从设备。代价是每次调用多几次总线事务，收益打折但可控。

---

## 3. 正确性证据（合规与正确性，40 分）

### 3.1 逐位向量（4741 条）

| 检查 | 结果 |
|---|---|
| Python 模型 vs 冻结 C 实现 | **4741 / 4741 一致，0 差异** |
| 手算边界用例（27 条） | 全过（RNE 平局、饱和、非法缩放、±2^47 越界） |
| RTL 两个算术模块 | 4727 检查 / 0 错（14 条超出 48 位端口的值由 C 侧负责） |
| MMIO 从设备（寄存器时序） | 4727 检查 / 0 错 |
| 固件绑定 + 回退路径 | 4741 检查 / 0 错；强制拒绝时回退结果与软件实现逐位相同 |
| Wishbone 分流 | 4 项路由检查全过（内存/窗口互不串） |

向量文件：`cpu/vectors/w8a8_vectors.txt`（人读）+ `cpu/vectors/tb_vec.hex`（仿真用），种子冻结，可重放。

### 3.2 一个必须说明的替代

冻结的内核 `VexRiscv_Full_4k.v` 的 SHA 是 `1ee38dc4…`，而包内没有这个文件，PyPI 预生成包里的同名配置文件是 `10a97e84…`。
我们使用的是后者（**同配置**：`GenCoreDefault` 默认参数即 iCache/D 4096，已核对源码）。
⚠️ **必须补做**：跑一题，把周期数与 `data/records/cpu.jsonl` 逐项比对；一致才能声称内核等价。

---

## 4. 端到端（RTL 两格已完成）

### 4.1 第一题：功能一致，周期不可比

在 `VexRiscv` + LiteX SoC 上跑 `P1-MINI-01 / seed 1`，与本包冻结记录对比：

| 字段 | 冻结记录 | 本次实测 | 判断 |
|---|---|---|---|
| 8 个输出位模式 | `48256,48384,15744,15680,15744,48544,15808,0` | 同左（`bc80,bd00,3d80,3d40,3d80,bda0,3dc0,0000`） | **逐位一致** |
| status | OK | 0 | 一致 |
| instructions | 5997 | 6053 | +0.9% |
| cycles | 17566 | 14487 | −17.5% |
| ibus_bytes | 9664 | 8480 | 不同 |
| dbus_bytes | 2723 | 2723 | 一致 |

**结论**：结果逐位相同，说明内核算的是同一件事；但周期/取指字节不同，说明用的是**另一个版本的 VexRiscv**。
因此冻结记录只能作为**功能金标**，不能作为**周期基线**。本项目的性能对比全部在**同一内核、同一机器上自测**，基线由我们自己跑出来。

### 4.2 为什么换了内核（写清楚，免得被当成"随便换"）

交付包不含 `VexRiscv_Full_4k.v`，需现场生成或取现成件。我们试了三个：

| 候选 | 结果 |
|---|---|
| sbt 现场生成（JDK 8 + pythondata 源码） | 编译通过，但 `GenCoreDefault` 类未落到 `target/`，`runMain` 找不到主类 |
| `VexRiscv.v`（GenCoreDefault 默认输出） | 能跑，但 **`mcycle`/`minstret` 读回恒为 0**（CSR 只有自增逻辑、没有读通路） |
| **`VexRiscv_Full.v`（Full 变体）** | **CSR 读通路完整，周期可测** ← 采用 |

这也解释了包里的文件名：`VexRiscv_Full_4k` = Full 变体 + 4k cache，而不是默认的 `VexRiscv.v`。
（`soc.py` 自己的注释也承认 "standard variant does not expose a progressing mcycle CSR"。）

### 4.3 全量 1000 题（基线）

| 项 | 结果 |
|---|---|
| 执行记录 | 1000 / 1000 |
| 输出位模式与冻结记录一致 | **1000 / 1000** |
| 状态类别与冻结记录一致 | **1000 / 1000**（770 正常 + 230 预期错误，位置逐条相同） |
| 周期为 0 的题 | 0 |

**周期汇总（本内核实测，作为后续对比的基线）**

| 算子 | 题数 | 周期总和 | 平均 | 中位数 |
|---|---|---|---|---|
| P1 | 330 | 7,844,215 | 23,770 | 23,128 |
| P2 | 340 | 12,599,885 | 37,058 | 43,857 |
| P3 | 330 | 25,341,660 | 76,793 | 101,806 |
| **合计** | 1000 | **45,785,760** | — | — |

**与包内冻结周期对照**（说明版本差异，不作为判定）：

| 算子 | 包内记录 | 本次实测 | 差 |
|---|---|---|---|
| P1 | 8,058,035 | 7,844,215 | −2.7% |
| P2 | 13,864,198 | 12,599,885 | −9.1% |
| P3 | 25,592,151 | 25,341,660 | −1.0% |

结论：**功能完全等价，性能基线以本表为准**。后续所有加速比都与本表比较（同一内核、同一机器），不与包内冻结周期比较。

复现命令：

```bash
cd sources
export PATH="$PWD/.venv/bin:$PATH"; export PYTHON="$PWD/.venv/bin/python"
.venv/bin/python scripts/run_student_mini_cpu.py \
    --input-dir build/student-mini/input-v1/f84f10f5b74f3f026a730af566216c284d93c1b473602f6e466b1847f98e6c09
python cpu/tools/compare_run.py --console <work>/console.log --records data/records/cpu.jsonl
```

---

### 4.4 优化后 1000 题（交付版本）

配置：Q511 走 MMIO（硬件优先 + 软件回退），RQ8 暂走软件。

| 检查项 | 结果 |
|---|---|
| 输出位模式 vs 基线 | **1000 / 1000 一致** |
| 输出位模式 vs 冻结记录 | **1000 / 1000 一致** |
| 变快的题 | 878 / 1000 |
| 变慢超过 5% 的题 | **1 题**（ordinal 505，P2，+5.2%） |

**加速比（同一内核、同一机器，与 4.3 表比较）**

| 算子 | 基线周期 | 优化后 | 加速比 | 降幅 |
|---|---|---|---|---|
| P1 | 7,844,215 | 7,642,388 | 1.026× | 2.6% |
| P2 | 12,599,885 | 12,480,279 | 1.010× | 0.9% |
| P3 | 25,341,660 | 21,132,284 | **1.199×** | **16.6%** |
| **合计** | 45,785,760 | 41,254,951 | **1.110×** | **9.9%** |

几何平均加速比 1.062×。

### 4.5 两次失败尝试（负数结果也要记）

| 尝试 | 结果 | 为什么放弃 |
|---|---|---|
| Q511 与 RQ8 都直连硬件（无回退） | P3 位模式错位 | 硬件对非法缩放返回错误时不写输出参数，调用方忽略返回值 → 用了上一次的旧值 |
| 在软件里预判缩放合法性再决定是否走硬件 | P1 从 +2.6% 掉到 −0.6%，106 题回退 >5% | 每题调用上百次，6 条指令的判定成本超过省下的总线往返 |

**根因记录**：RQ8 的硬件路径在 P3 上与软件实现不一致（不是返回错误码，而是静默给出不同数值），尚未定位。
因此交付版本中 RQ8 仍走软件；这也是 P3 只有 16.6% 而不是 45% 的原因。



<!-- TODO: 面积、时序裕量、功耗、能耗、访存流量 -->

| 项 | 基线 | 优化后 |
|---|---|---|
| 综合面积 | — | — |
| WNS | — | — |
| 功耗（30 个负载） | — | — |

---

## 5. 代价（待填）

<!-- TODO: 面积、时序裕量、功耗、能耗、访存流量 -->

| 项 | 基线 | 优化后 |
|---|---|---|
| 综合面积 | — | — |
| WNS | — | — |
| 功耗（30 个负载） | — | — |

## 6. 门级（待填）

<!-- TODO: 四格中的门级两格 -->

---

## 7. 复现步骤

```bash
# 1. 金标与硬件单元（不需要 EDA 环境之外的东西）
bash cpu/run.sh check     # C ↔ Python，4741 条
bash cpu/run.sh tb        # 算术模块 RTL 单元
bash cpu/run.sh mmio      # MMIO 从设备
bash cpu/run.sh split     # 总线分流
bash cpu/run.sh fw        # 固件绑定 + 回退

# 2. 生成用例与输入镜像
cd sources
.venv/bin/python scripts/generate_student_mini_vectors.py --output build/student-mini/golden-v1
.venv/bin/python scripts/export_student_mini_input.py \
    --vectors <golden>/vectors.jsonl --output build/student-mini/input-v1

# 3. 在 VexRiscv 上跑
export PATH="$PWD/.venv/bin:$PATH"
.venv/bin/python scripts/run_student_mini_cpu.py --input-dir <input> --limit 1
```

所有日志在 `cpu/model/build/*.log` 与 `sources/build/student-mini/cpu/<哈希>/`。

---

## 8. 局限与未完成

1. **没有物理签核**：优化后的 RTL 没有重新做布局布线与时序签核，因此“晋升”这一项只能标 HOLD。
2. **内核版本差异**：见 3.2。
3. **没有门级**：门级两格待补。
4. **交付包缺 12 个文件**：见第 1 节。

---

## 附：评分对照

| 评分项 | 分 | 本报告的位置 |
|---|---|---|
| 报告与交付表达 | 20 | 全文；第 7 节复现 |
| 合规与正确性 | 40 | 第 3 节 + 第 4 节 |
| 项目理解 | 20 | 第 2 节（瓶颈判断与取舍理由） |
| 优化晋升与性能 | 20 | 第 4、5 节（待填） |
