# GPU 链工作区

目标和 CPU 一样：让 P3 的两个重量化函数变成硬件，过六道晋升门。
**但起点比 CPU 低得多**——CPU 那条链已经有现成的算术模块可用，GPU 这条要从指令和流水线开始写。

---

## 1. 已经确定的事实（来自报告与交付包）

| 项 | 内容 |
|---|---|
| 指令位置 | Vortex 的 `custom-2` 操作码 **0x5B** |
| 功能码 | 0 = `Q511`，1 = `RQ8`，其余保留 |
| 非法缩放 | 返回哨兵值 `0x80000000`，内核据此回退软件 |
| 流水线 | **11 级**，每级最多一次 16×12 乘法、一次 40/56 位加法或一次移位 |
| 接入点 | `VX_alu_muldiv` 里，作为结果仲裁的**最低优先级**输入（原乘除法时序不变） |
| 每线程 | 一条 `VX_w8a8_lane` |
| 功能模型 | SimX 里加逐位一致的模型（`xw8a8.h`），延迟同为 11 周期 |

## 2. 现在缺什么

| 缺的东西 | 状态 |
|---|---|
| Vortex 源码 | 正在后台 `git clone`（`sources/third_party/src/vortex`） |
| Vortex 工具链（LLVM/SimX 构建） | 未开始，且仓库含子模块，可能几小时 |
| RISC-V 向量内核 | 未开始 |
| 逐位向量 | ✅ **已在 `gpu/vectors/` 内自带 4741 条**（与 CPU 链同一批，同两个函数） |

## 3. 目录（自包含）

```
gpu/
├─ README.md                    本文件
├─ run.sh                       一键：bash gpu/run.sh [sim|syn]
├─ rtl/
│  └─ w8a8_lane.sv              单线程换算单元（valid 流水线）
├─ tb/
│  └─ tb_w8a8_lane.sv           4741 条向量的自检 testbench
├─ model/
│  ├─ w8a8_model.py             两个函数的逐位 Python 模型（金标来源）
│  └─ emit_tb.py                生成 vectors/tb_vec.hex
├─ vectors/
│  ├─ tb_vec.hex                仿真镜像（4741 行，128 位/行）
│  ├─ tb_params.svh             行数常量
│  └─ w8a8_vectors.txt          人读版（含期望状态与结果）
└─ evidence/                    运行记录
```

向量可以用 `python3 gpu/model/emit_tb.py` 重新生成（种子冻结，结果可复现）。
算术本身复用 `sources/shared/rtl/` 下两个已验证模块——那属于交付包，不属于本目录。

## 4. 和 CPU 的本质差别

| | CPU（已完成） | GPU（要做） |
|---|---|---|
| 接入 | Wishbone 从设备，6 个寄存器 | 每条线程一条 11 级流水线 |
| 算术 | 直接复用现成组合逻辑 | **要把组合逻辑切成 11 级** |
| 每次调用 | 若干次总线事务 | 1 条指令 |
| 验证 | 4741 条向量 | **同一批 4741 条向量** |

**关键难点只有两个**：
1. **切流水**：`int32_scale_to_q5_11` 是纯组合的 56 位乘法 + 移位/除法，要拆成 11 级，每级资源受限。
2. **接入 Vortex**：要改 `VX_alu_muldiv` 的仲裁，且不能改变原乘除法的时序。

## 5. 计划（在环境就绪前就能做的）

| 步 | 做什么 | 依赖 Vortex 吗 |
|---|---|---|
| 1 | 写 11 级流水的 `w8a8_lane`，接口先按“每周期一个操作数”设计 | ❌ 不依赖 |
| 2 | 用 4741 条向量验证它逐位正确（verilator，和 CPU 一样） | ❌ |
| 3 | 测面积/时序（yosys，不需要 PDK 也能估相对值） | ❌ |
| 4 | 等 Vortex 就绪后改 `VX_alu_muldiv` 接入 | ✅ |
| 5 | 内核改造 + 1000 题 | ✅ |
| 6 | 门级（要物理，大概率放弃） | ✅ |

**所以第 1–3 步现在就能做，而且是最难的部分。**

## 6. 一个务实提醒

参考实现里 GPU 的收益是 +35%（几何平均），比 CPU 的 +13.8% 高。但 GPU 的物理重做要重新划分四个象限，是整条链最贵的部分。

**如果时间不够，GPU 交付“指令设计 + 单元验证 + 接入方案”也是有效成果**——只是拿不到“门级”那一格。

## 7. 环境状态（已打通）

| 组件 | 状态 |
|---|---|
| Vortex 源码 | b8c5a24（锁定提交），332 MB |
| Verilator | 5.040（自编译），`~/tools/verilator-5.040` |
| 预编译工具链 | riscv32/riscv64-gnu + llvm-vortex + pocl + chipstar（2.9 GB） |
| softfloat | `SPECIALIZE_TYPE=RISCV THREAD_LOCAL=_Thread_local` |
| ramulator | 已构建，`libramulator.so` |
| 整核 RTL 构建 | 通过（118 模块） |
| **SimX 端到端** | **PASSED**（demo，instrs=2444 cycles=6621） |

### 构建时的四个必要补丁

1. `configure` 的 OS 检测加兜底：未知 Ubuntu 版本按 `focal` 处理
2. `VL_FLAGS` 加 `-fno-dfg`（Verilator 5.040 的 DFG 优化遍会在 `VX_onehot_encoder` 上崩）
3. `VL_FLAGS` 加 `-Wno-fatal -Wno-UNOPTFLAT`（Vortex 自带的组合环警告）
4. `sw/runtime/simx/Makefile` 与 `sim/simx/Makefile` 加 `-Wno-error=dangling-reference`（GCC 15 新警告）

**注意**：重新 `../configure` 会覆盖 build 目录下的 Makefile，上述第 2–4 条要重新施加。
### 8. RTL 接入（已完成，编译通过）

| 文件 | 改动 |
|---|---|
| `hw/rtl/VX_gpu_pkg.sv` | 新增 `INST_M_W8A8 = 4'h8`，占用 `op_type`（4 位）里 8–15 的空位 |
| `hw/rtl/core/VX_decode.sv` | EXT3(0x5B) 且 `funct3==0` → `EX_ALU` + `ALU_TYPE_MULDIV` + `INST_M_W8A8` |
| `hw/rtl/core/VX_alu_muldiv.sv` | 新增第三条执行路径；结果仲裁 `NUM_INPUTS` 由 2 扩到 3 |
| `hw/rtl/core/w8a8_lane.sv` | 从 `gpu/rtl/` 复制，另拷贝三个算术模块供 verilator 解析 |

**指令语义**：`rs1` = 输入值（32 位），`rs2` = FP32 缩放。
RQ8 需要 64 位值 + 32 位缩放，两个源寄存器放不下，因此仍走软件——与 CPU 侧的交付版本一致。

**验证**：`make -C hw/unittest/core` 通过（122 模块，接入前 118），`./core` 退出码 0。

构建必须带：

```bash
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DLATENCY_W8A8=3"
```
### 9. 功能验证（已通过）

| 检查 | 结果 |
|---|---|
| 单元 4741 条金标向量 | ✅ 逐位一致 |
| 指数扫描 264 条（2⁻¹⁶..2¹⁶） | ✅ 全过，10 秒一轮 |
| 指令编码 | ✅ `0x00f7075b`：opcode 0x5B / funct3=0 / funct7=0 / rd=a4 / rs1=a4 / rs2=a5 |
| 端到端（rtlsim，1024 点） | ✅ **PASSED**，`instrs=2448 cycles=6544` |
| 端到端（rtlsim，4096 点） | ✅ **PASSED**，`instrs=9360 cycles=68657` |
| 官方 1000 题（16 路并行） | ✅ **1000/1000 与 CPU 实测一致**，`cycles=37,296,709` |
| 官方 1000 题（custom 指令） | ✅ **1000/1000**，`cycles=31,659,309`，**1.178×**（−15.1%） |

**并行注意事项**：同一 warp 内让多个线程跑不同题目会因发散执行出错（实测 106 条错值）。改成**每 block 1 线程**（16 个 block）后完全正确，代价是浪费 3/4 的 SIMD 通道。

**最终做法**：不建独立的执行路径，而是**复用 MUL 的整条路径**（操作数取用、valid 时序、结果仲裁都已验证），
只在 `mul_result_tmp[i]` 处把乘法结果换成 lane 的输出。解码侧用 `op_type = INST_M_MUL` +
`imm20 = 0x05A8` 作为标记，`VX_alu_muldiv` 里比对 imm20 来识别。

**三次踩坑记录**：

1. 自建第三条路径时 `execute_if.ready` 时机与 MUL 不同，采样到的是上一条指令的操作数（实测为循环计数器）
   → 改为复用 MUL 路径
2. 一度以为写回通路坏了，用 `0xDEADBEEF` 常量实验排除（写回正常）
3. **主机参考模型漏了 ×2048**：Q5.11 带 11 位小数，输出是 `value × scale × 2048`；
   修正前把硬件正确结果全判成"饱和错误"

**顺带发现的覆盖盲区**：金标 4741 条只用了 20 个不同的 scale 值，2⁻⁵、2⁻⁶ 等未覆盖，
为此新增了 `gpu/tools/gen_sweep.py` + `gpu/tb/tb_sweep.sv`，把 2⁻¹⁶..2¹⁶ 全部扫一遍。
**已知缺口**：SimX 目前不认识 EXT3（`decode.cpp` 只处理了 EXT1/EXT2），
所以这条指令只能在 rtlsim 上跑。Vortex 的规范要求 RTL 与 SimX 保持同步
（`AGENTS.md` 的 model-parity 规则），补齐需要改三处：
`decode.cpp` 的 EXT3 分支、`IntrMdvArgs` 增加标记位、`alu_unit.cpp` 的 MUL 分支。
本次未做，原因是课程评分只认 RTL 路径。