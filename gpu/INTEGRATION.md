# GPU 接入方案（Vortex custom-2 / 0x5B）

> 基于 `sources/third_party/src/vortex` 源码（332 MB，3,904 文件）实地核对。
> 这份文档的作用：把“接哪里、改哪几行、怎么验”钉死，剩下的是机械工作。

---

## 1. 已经核对过的源码事实

| 事实 | 位置 |
|---|---|
| `INST_EXT3 = 7'b1011011`（即 **0x5B**，custom-2） | `hw/rtl/VX_gpu_pkg.sv:495` |
| 解码器对 EXT3 有专门分支 | `hw/rtl/core/VX_decode.sv:186`、`:1235` |
| EXT3 当前被 **TFU（超越函数单元）** 占用 | `VX_decode.sv:1235` → `ex_type = EX_SFU` |
| 乘除单元（参考实现的接入点） | `hw/rtl/core/VX_alu_muldiv.sv`（11.8 KB） |
| 该单元的接口 | `VX_execute_if.slave` → `VX_result_if.master` |
| SimX 功能模型目录 | `sim/simx/` |

**关键结论（已确认）**：TFU 通过 `-DVX_CFG_EXT_TFU_ENABLE` **按需开启**，只有 `tfu`、`logic_gate`、
`a100_lite_m4_b4c` 这几个 app 的配置会定义它。**默认构建里关闭，0x5B 是空槽**，
所以本方案可以直接占用 EXT3，不需要另选编码。

## 2. 编码约定（沿用参考实现的语义）

| 字段 | 值 | 含义 |
|---|---|---|
| opcode | 0x5B | custom-2 |
| funct3 | 0 | 本单元的指令类 |
| funct7 | 0 | 保留 |
| rs2[0] | 0 / 1 | 0 = Q511，1 = RQ8 |
| scale 超范围 | 返回 `0x80000000` | 内核据此回退软件 |

这样内核只需两条 `asm volatile`，和参考实现的“先发指令、遇哨兵回退”完全一致。

## 3. 改动清单（四处 RTL + 一处模型 + 一处内核）

| # | 文件 | 改什么 |
|---|---|---|
| 1 | `hw/rtl/VX_gpu_pkg.sv` | 在乘除的 op_type 枚举里加 `INST_M_W8A8`；加 `is_m_w8a8()` 判定函数 |
| 2 | `hw/rtl/core/VX_decode.sv` | 在 EXT3 分支里加：`funct3==0 && funct7==0` 时 `ex_type = EX_MULDIV`、`op_type = INST_M_W8A8`、`op_args` 带上 rs2[0] 与缩放因子 |
| 3 | `hw/rtl/core/VX_alu_muldiv.sv` | 例化 `w8a8_lane`；把它的输出接进结果仲裁的**最低优先级**（原乘除法路径不变） |
| 4 | `hw/rtl/core/w8a8_lane.sv`（新增） | 就是 `gpu/rtl/w8a8_lane.sv`，改成 Vortex 的命名/复位风格 |
| 5 | `sim/simx/…` | 加逐位一致的模型，延迟与 RTL 对齐 |
| 6 | 内核 `.c` | 两个换算函数改成发指令；拿到哨兵值时回退软件 |

## 4. 验证顺序（每步都有明确的通过标准）

| 步 | 做什么 | 通过标准 |
|---|---|---|
| 1 | 单元仿真 | `bash gpu/run.sh` → 4741/4741 ✅ **已完成** |
| 2 | 接进 ALU 后，跑单元级 testbench（`hw/unittest/alu_muldiv/`） | 原乘法用例不回归 |
| 3 | SimX 模型与 RTL 逐位对齐 | 同一批向量，两者输出相同 |
| 4 | 单题端到端 | 输出 token 与基线一致 |
| 5 | 1000 题 | 与基线逐位一致 + 记录周期 |

## 5. 已知风险

1. **TFU 与 0x5B 的冲突**：已确认默认关闭（见第 1 节），因此只需保证我们的构建不加
   -DVX_CFG_EXT_TFU_ENABLE 即可。
2. **Vortex 构建**：SimX/RTLSIM 需要 Vortex 自己的工具链（`vortex-toolchain-prebuilt`），
   仓库里没有预编译版本，可能要额外下载。
3. **流水线深度**：我们的 `w8a8_lane` 目前是 4 级、组合算术。参考实现是 11 级、每级一次
   16×12 乘法。若照搬 4 级，关键路径会很长；若要做 11 级，就要把除法拆段（见第 6 节）。

## 6. 为什么是 11 级（对报告有用）

`q22_requantize_int8` 里是 **64 位除以 24 位**。yosys 综合结果显示：

```
w8a8_lane   42,891 个通用单元
```

其中绝大多数来自这个组合除法。参考实现把它拆成 11 级、每级最多一次 16×12 乘法，
本质上是把“一次做完的除法”换成“流水化的逐位/逐段除法”。

**所以 GPU 这条链的核心难点不是“写指令”，而是“把除法流水化”。**
这一点在报告里是“项目理解”的加分项。

---

## 7. 代码位置（已实地核对，v b8c5a24）

### `hw/rtl/core/VX_alu_muldiv.sv`（340 行）

| 行 | 内容 | 我们要做什么 |
|---|---|---|
| ~46 | `mul_valid_in = execute_if.valid && is_mulx_op` | 照抄一条 `w8a8_valid_in` |
| ~47 | `mul_ready_in` / `mul_valid_out` | 照抄 |
| ~80 | `VX_shift_register`（DEPTH=`LATENCY_IMUL`） | 换成 `LATENCY_W8A8` |
| ~322 | `execute_if.ready = is_mulx_op ? mul_ready_in : div_ready_in` | 改成三级选择，加 `is_w8a8_op` |
| ~325 | `VX_stream_arb #(.NUM_INPUTS(2)) rsp_buf` | 改成 `NUM_INPUTS(3)`，多一路 `{w8a8_hdr, w8a8_result}` |

### 关键点：结果仲裁是“两输入”，必须扩成三输入

原代码只有一个 2 路仲裁器把乘法和除法的结果合并。我们的单元是第三条路径，
所以 `rsp_buf` 的 `NUM_INPUTS`、`valid_in`、`data_in` 都要加一路。
这是唯一一处“结构性”改动，其余都是照抄现有写法。

### `sw/runtime/simx/` 的模型

SimX 里对应的是 `alu_unit.cpp`（功能）与 `alu_unit.h`（时序）。
RTL 加了新指令后，SimX 必须同步，否则 `model_parity` 门会失败（周期差 >5%）。