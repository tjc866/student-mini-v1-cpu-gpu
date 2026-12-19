# 项目现状与后续（2026-12-12 更新）
> ⚠️ **历史状态快照**（2026-12-12）：最新现状见 `HANDOFF.md` 末尾 与 `cpu/REPORT.md`（桌面 `REPORT-完整版.md`）。


## 一、已经完成并可交付

| 项 | 结果 | 证据位置 |
|---|---|---|
| CPU 硬件单元（Q5.11 + RQ8） | 4727 条向量 0 错 | `cpu/evidence/` |
| CPU 固件绑定 | 4741 条 0 错 | 同上 |
| **CPU 1000 题** | **1000/1000 一致，1.324×**（P3 1.786×），零回退 | `cpu/evidence/run-optimized-v2/` |
| GPU custom-2 指令 | 指令端到端 PASSED（1024/4096 点） | `gpu/evidence/rtlsim-w8a8*.log` |
| **GPU 官方 1000 题** | **1000/1000 一致**（16 路并行） | `gpu/evidence/serial-1perwarp.txt` |
| **GPU 指令加速比** | **1.178×**（周期 −15.1%，指令 −14.4%） | `gpu/evidence/ops-{software,hardware}.txt` |
| **块级综合 + STA** | **328,517.57 µm² / 62,699 cells；Setup WNS −356.31 ns、Hold +0.45 ns** | `gate/logs/sta-block.log` |
| 报告 | §0–§9 + 附 A/B，自评 **74 分** | `cpu/REPORT.md` |
| 答辩材料 | 5 分钟逐字稿 + 演示脚本 + 预设问答 | `cpu/答辩讲稿.md`、`cpu/答辩提纲.md` |

## 二、关键负结果（写进报告了）

块级 STA 显示 **Setup WNS −356.31 ns**，关键路径连续穿过 `q22_requantize_int8`
的组合 64 位除法。这和面积数据（除法占 96% 的单元）互相印证，
也正是参考实现要把它切成 11 级流水的原因。

**口径**：综合后 STA（理想时钟、无寄生），不等于布线后签核。

## 三、做不了的部分（有明确原因）

| 项 | 缺什么 | 为什么补不上 |
|---|---|---|
| **整芯片布线** | 12 SRAM + 25 ROM 的 LEF/LIB | 需 OpenRAM 重新生成 37 个宏，约 74 小时 |
| **门级仿真** | 端口轨迹录制 + 宏模型 | 门级顶层暴露 DFI（DDR 接口），RTL 仿真顶层没有；VCD 只覆盖短窗口 |
| **NanoChat 重跑** | `nano_session.c` 真实源码 | 交付包里是 9 行占位 |
| **OpenROAD** | spdlog/fmt ABI 冲突 | 链接失败；修需重编 spdlog 或全量重编（1.5 小时+，不确定） |
| GPU SimX 模型 | 需改 decode/args/alu | 不计分，记录在 `gpu/README.md` |

## 四、剩余 4.5 天怎么用

| 优先 | 任务 | 时间 | 收益 |
|---|---|---|---|
| 1 | **向同学要 37 个宏的 LEF/LIB** | 今天 | 解锁整芯片（+3~5） |
| 2 | 报告按 G1–G14 重写 + 答辩排练 | 1 天 | +3~5 |
| 3 | 拿到宏后跑整芯片布线 | 2–3 天 | 78–80 |
| 4 | Q5.11-only 变体综合（证明除法是唯一瓶颈） | 2 小时 | 论证更硬 |

## 五、常用命令

```bash
# 自动命令队列（Agent 用）
nohup bash agent_run.sh > .agent/watcher.log 2>&1 &

# 块级综合 + STA 一键复现
bash gate/run_sta.sh

# 结果
cat gate/logs/sta-block.log | grep -E "^wns|^tns"
```

## 六、环境踩坑记录（11 个问题）

swig → boost → absl → spdlog/fmt/eigen → lemon（无 CMake 配置，手写）→
or-tools 9.14（预编译包）→ boost serialization 版本冲突 → CUDD（源码编译）→
ICU → zstd → LEMON C++20 不兼容（改 allocator 调用）→ absl 版本冲突 →
**最终 spdlog/fmt ABI 冲突导致链接失败**

这段本身就是"复现他人工作"的实证素材。
