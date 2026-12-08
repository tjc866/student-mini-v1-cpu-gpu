# CPU 链工作区

目标：让 CPU 上 P3 的两个重量化函数从软件实现变成硬件单元，过六道晋升门，拿到“微架构”这一层的分。

这个目录只做 CPU，不碰 GPU。

---

## 1. 先说三个已经查清的事实

**① 算术是现成的，不用从零写。**

```
sources/shared/rtl/int32_scale_to_q5_11.sv   // value(int32) × scale(fp32) → Q5.11，RNE + 饱和
sources/shared/rtl/q22_requantize_int8.sv    // value_q22 × scale(fp32) → INT8，RNE + 饱和
```

这两个模块已经在 P1/P3 的加速器链里被例化过（`p1_dma_operator_b0`、`p3_expert_row_b0`、`p3_post_gemm_b0`），所以它们的算术是对的，你不需要重新发明。

**② CPU 顶层目前只有一条总线，没有任何外设。**

`sources/shared/rtl/cpu_vexriscv_physical_top.sv` 的结构是：

```
VexRiscv core --iBus/dBus(Wishbone)--> cpu_wishbone_litedram_adapter --> cpu_local_sram_endpoint
```

没有地址译码、没有 MMIO 窗口。想挂任何东西，都得在适配器前面加一层。

**③ VexRiscv 是生成出来的 Verilog，不是手写 RTL。**

`build/vexriscv-profiles/VexRiscv_Full_4k.v` 由 `pythondata-cpu-vexriscv` 的 `GenCoreDefault` 生成，SHA 锁在 `manifest.json` 里。它**没有**留 custom 指令的入口。

---

## 2. 两条路，先走 B

| | **A：CFU 自定义指令**（参考实现的选择） | **B：MMIO 协处理器** |
|---|---|---|
| 改哪里 | 重新生成 VexRiscv（Scala 插件 + sbt） | 只改 `cpu_vexriscv_physical_top.sv` 和固件 |
| 风险 | 高：生成器版本固定、缓存/时序全变、SHA 全变 | 低：加法器 + 译码器 + 一次总线 mux |
| 每次调用 | 1 条指令 | 2 写 + 1 读（约 6–12 周期） |
| 预估 P3 收益 | +34.7%（参考值） | +15% ~ +25% |
| 评分归属 | 微架构 | 微架构（同样算） |
| 工作量 | 3–5 天（含调试） | 半天到 1 天 |

**建议**：先用 B 把整条链（正确性 → 门级 → 物理 → 功耗）跑通，拿到一个能晋升的结果；A 作为提升项，有余力再做。理由很实在——`b13` 那次的教训就是“硬件改得漂亮，物理没收敛，一分没有”。

---

## 3. 这个目录里已经有什么

```
cpu/
├─ model/
│  ├─ w8a8_model.py      两个函数的逐位 Python 模型（金标）
│  └─ c_harness.c        在 WSL 里用 gcc 比对 C 与 Python，证明金标可信
├─ vectors/
│  └─ w8a8_vectors.txt   4741 条向量：边界 + 随机，种子冻结
└─ rtl/                  （待写：MMIO 从设备 + 总线 mux）
```

**模型已自测 27 条边界全过**，包括：
- 缩放因子非法（0、负数、±inf、NaN、刚越界）→ 返回 −2
- Q5.11 饱和：+16.0 → 32767、−16.0 → −32768
- RQ8 的 RNE 平局：0.5→0、1.5→2、126.5→126、127.5→127
- `±2^47` 越界 → −3

**向量文件格式**（`#` 开头是注释）：

```
op value_u64_hex scale_u32_hex status result_hex
op: 0 = Q5.11（结果 16 位），1 = RQ8（结果 8 位）
status: 0 正常；−2 缩放因子非法；−3 值越界（这两种情况结果无意义）
```

---

## 4. 现在就做：一条命令证明金标是对的

在 Ubuntu（WSL）终端里只跑这一条，脚本会自己装 gcc、编译、比对：

```bash
bash /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/run.sh
```

（手工版如下，等价，供排错用：）

```bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/model
gcc -O2 -I ../../sources/software -I ../../sources/software/include \
    c_harness.c ../../sources/software/operator_scalar.c -o c_harness
./c_harness ../vectors/w8a8_vectors.txt
```

期望输出：

```
4741 rows, 4741 checked, 0 mismatches
```

如果对不上，说明我的 Python 模型有错——**先修模型，再动硬件**。这一步过不了，后面全是白干。

---

## 5. 后面的顺序（每步都有明确验收）

| 步 | 做什么 | 验收 |
|---|---|---|
| 1 | C 与 Python 比对 | `0 mismatches` |
| 2 | 给两个现成 RTL 模块写 TB，喂同一份向量 | 与第 1 步的期望逐行相同 |
| 3 | 写 MMIO 从设备 + 总线 mux，接进 CPU 顶层 | 单测：写/读寄存器序列，读回正确 |
| 4 | 固件把两个函数改成“先写寄存器、再读结果”，非法时回退软件 | 1000 题 RTL 全对（与 baseline 逐位相同） |
| 5 | 门级重放同样 1000 题 | 四格全对 |
| 6 | 重综合 + 重新跑物理（ROM 只有 00/01/06/08/24 五块内容变） | WNS≥0、DRC 0、天线 0 |
| 7 | 功耗重测（统一翻转率法） | 30 个负载齐全 |
| 8 | 对照实验：只开 MMIO / 只换内核 / 都开 | 证明收益来自硬件，不是编译器 |

---

## 6. MMIO 从设备的接口（写 RTL 前先定死）

```
基地址：0x4000_0000（SRAM 之外的窗口，需在 cpu_vexriscv_physical_top 里加译码）
0x00 W  op        [0]=0 走 Q5.11，[1]=1 走 RQ8
0x04 W  value_lo  value[31:0]
0x08 W  value_hi  value[63:32]（Q5.11 忽略）
0x0C W  scale     FP32 原始位模式
0x10 W  go        写 1 启动（组合逻辑下一拍出结果）
0x14 R  result    [15:0] Q5.11 或 [7:0] int8（符号扩展）
0x18 R  status    0 正常；1 缩放因子非法；2 值越界
```

软件侧一次调用 = 4 次写 + 1 次写 go + 1 次读 result ≈ 6 条 store/load。

**注意**：非法缩放因子必须能用 status 区分出来，否则回退逻辑不成立——这是“保护”那一项的证据。

---

## 7. 还没有的东西（别以为是做完了）

- `rtl/` 是空的。等你的 verilator 能跑起来我再写，**没仿真的 RTL 交给你等于害你**。
- 固件的内联汇编 / MMIO 版本还没写。
- 物理和功耗那两步完全没开始，那才是这条链最花时间的部分。

## 8. 进度

- [x] 金标模型（`model/w8a8_model.py`），27 条手算边界全过
- [x] 4741 条向量（`vectors/w8a8_vectors.txt`）
- [x] **C 与 Python 逐位一致：4741/4741，0 mismatches**
- [x] **单元 RTL：4727 checked / 14 skipped，0 mismatches**（跳过的 14 条是超出 48 位端口的值，C 那边已验）
- [x] **MMIO 从设备：4727 checked / 14 skipped，0 mismatches**
- [x] **Wishbone 分流：内存/窗口各走各路，互不串**（`split`）
- [ ] 固件绑定 + 回退（`fw`，host 上可测）
- [ ] 接进 CPU 顶层跑起来（`cpu_top_w8a8.sv` 已写，缺 VexRiscv 与固件）
- [ ] 固件改造 + 1000 题 RTL/门级四格
- [ ] 重综合 + 物理签核 + 功耗
- [ ] 写进报告

**rtl/ 文件地图**

| 文件 | 作用 | 状态 |
|---|---|---|
| `w8a8_mmio.sv` | 新硬件：Wishbone 从设备，6 个寄存器 | 已仿真 |
| `wb_split2.sv` | 地址译码 + 2:1 总线 mux | 待仿真 |
| `cpu_top_w8a8.sv` | 带窗口的 CPU 顶层（复制包内顶层 + 分流） | 待集成 |
| `tb_w8a8.sv` | 两个算术模块的单元测试 | 已通过 |
| `tb_w8a8_mmio.sv` | MMIO 寄存器时序测试 | 已通过 |
| `tb_wb_split2.sv` | 分流器测试 | 待跑 |


## 9. 最后交什么
**不是交这个文件夹**，是交整包 + 报告。按第 14 栏的百分制：

| 项 | 分 | 你要拿什么证明 |
|---|---|---|
| 报告与交付表达 | 20 | 报告说清改了什么、为什么、怎么复现 |
| 合规与正确性 | 40 | 四格（优化前后 × RTL/门级）1000 题全对，逐题可比 |
| 项目理解与研究能力 | 20 | 瓶颈判断 + 对照实验（E0/F1 那种），排除别的解释 |
| 优化晋升与交互性能 | 20 | 六道门全过 + 实测提速 + 代价（面积/时序/功耗/能耗/流量） |

`cpu/` 是**干活和攒证据的地方**：日志、向量、RTL、脚本都留在这儿，最后按上面的四项把结论和证据链写进报告。评分看的不是“你说它快了”，是“别人能照着你的日志复现出来”。

所以从现在起，这个目录里的每个产物都要能回答三个问题：**这是什么、怎么重跑、结果是什么**。


## 10. 环境与内核（2026-12-08 记录）

工具链现状：

| 工具 | 版本 | 来源 |
|---|---|---|
| verilator | 5.032 | apt |
| yosys | 已装 | apt |
| gcc / g++ / make | 15.2.0 | apt |
| Python | 3.14.4（venv） | 课程脚本 |
| JDK 8 | Temurin 1.8.0_514 | 清华镜像（`~/jdk8`） |
| JDK 17 / 11 | 系统安装 | apt，仅备用 |

**为什么装 JDK 8**：VexRiscv 的 Scala 2.11 构建需要它。JDK 11/17 会对 Maven 里老格式 jar 报 `Invalid CEN header`（严格 zip 校验），并连带报 `object java.lang.Object in compiler mirror not found`。换成 JDK 8 后报错消失。

**内核来源（重要，报告要写）**：

- 目标文件：`sources/build/vexriscv-profiles/VexRiscv_Full_4k.v`
- 冻结 SHA：`1ee38dc4b0f3a2ce08de9df1f8e2bb8fceb628a89adb7f624f38ae44cebe9fcc`
- 实际使用：`10a97e84013b214c9fb480e594e438f8b1b5b76121a2545cb6489c7e29679f76`
  （`pythondata-cpu-vexriscv 1.0.1.post407` 自带的 `VexRiscv.v`）

理由：`GenCoreDefault` 的默认参数就是 iCache 4096 / dCache 4096（见 `src/main/scala/vexriscv/GenCoreDefault.scala` 的 `ArgConfig`），与清单里的生成命令一致；差别只是 VexRiscv 源码小版本。

**等价性验证方式（必须做）**：跑一题，把周期数与 `data/records/cpu.jsonl` 的冻结记录逐项比对。一致即证明等价；不一致则必须回头解决 sbt 生成（当前 `GenCoreDefault` 的类在 `/mnt/d` 上没有编出来）。

**未完成的环境项**：`litex`（pip）、`gcc-riscv64-unknown-elf`（apt）、ORFS 源码（物理阶段用，向导脚本缺失，需要手工按 `sources.lock.json` 的 commit 克隆）。
