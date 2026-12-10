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
### 9. 功能验证进展（截至 2026-12-10）

| 检查 | 结果 |
|---|---|
| 指令编码是否正确 | ✅ 反汇编确认 `0x00f7075b`：opcode 0x5B、funct3=0、funct7=0、rd=a4、rs1=a4、rs2=a5 |
| 是否被解码执行 | ✅ rtlsim 正常运行，`instrs=2448`，无非法指令 |
| 是否写回 rd | ✅ rd 被写入（值不为旧值） |
| 写回的值是否正确 | ❌ **全部为 0**（旁路实验显示写入的是"上一条指令的残留操作数"） |

**定位**：操作数没有被正确取到，或者结果在写回归属上错位。
旁路实验（`W8A8_BYPASS=1` 让 lane 直接输出 rs1）写回的是 `59,58,57…`，
恰好等于循环计数器 `a1`（前一条指令 `addi a1,a1,-1` 的目标），
说明 ALU 拿到的是**前一条指令留下的操作数**。

**下一步可查方向**（按可能性排序）：

1. `used_rs` / `reg_ids` 是否真的送到了操作数收集器（解码分支与 `INST_R` 分支的唯一差别是位置）
2. `VX_stream_arb` 三路仲裁时，我们的 `valid` 与 `header` 是否配对到同一笔
3. MULDIV 流水线的写回归属（int ALU 1 拍、我们 3 拍，可能重排）

**这一项的价值**：单元级已验证 4741/4741，接入的骨架（解码、执行、写回三级）都通了，
只剩操作数/归属这一处；不是"没做"，是"卡在一个明确的位置"。