# 交接文档（2026-12-12 17:35）

## 一、交付物现状（可提交）

| 项 | 结果 | 证据 |
|---|---|---|
| CPU 硬件单元（Q5.11 + RQ8） | 4727 条向量 0 错 | `cpu/evidence/` |
| CPU 1000 题 | **1000/1000，1.324×**（P3 1.786×），零回退 | `cpu/evidence/run-optimized-v2/` |
| GPU custom-2 指令 | 端到端 1024/4096 点 PASSED | `gpu/evidence/rtlsim-w8a8*.log` |
| GPU 官方 1000 题 | **1000/1000**（16 路并行） | `gpu/evidence/serial-1perwarp.txt` |
| GPU 指令加速 | **1.178×**（周期 −15.1%、指令 −14.4%） | `gpu/evidence/ops-{software,hardware}.txt` |
| 块级综合 + STA | 面积 **328,517.57 µm² / 62,699 cells**；Setup WNS **−356.31 ns**、Hold **+0.45 ns** | `gate/logs/` |
| 门级流水线可运行性 | 网表编译通过（146,943 网络、0 悬空）；引擎 1,358 周期/秒 | `gate/logs/gatesim-*` |
| SRAM 宏模型 | LEF（754.56×1080 µm）+ 近似 LIB | `gate/models/` |
| GPU 单元块级 STA | 面积 **322,671.97 µm² / 61,983 cells**；Setup WNS **−351.19 ns** | `gate/logs/sta-lane.log` |
| 报告 | §0–§10 + 附录，自评 **79 分** | `cpu/REPORT.md` |
| 答辩材料 | 5 分钟讲稿 + 演示脚本 + 问答 | `cpu/答辩讲稿.md`、`cpu/答辩提纲.md` |

## 二、当前卡住的事（需要手动处理）

### 2.1 WSL 的 cron 没启动 → keeper 不工作

```bash
sudo service cron start          # 启动 cron
service cron status              # 确认在跑
```

启动后 `agent_keeper.sh` 每 5 分钟会自动：
- 杀掉跑超过 30 分钟的 `cmake`/`make`/`yosys`/`Vsim`（卡死的）
- 在 watcher 挂掉时重启它

**注意**：WSL 默认不启动 cron，需要 sudo service cron start 一次（开机后）。

### 2.2 队列里现在堵着 `061`

`061` 是 GPU 单元的 yosys 综合，已经跑了 35 分钟没结束（CPU 单元同类任务只要 2.5 分钟）。
清掉它：

```bash
pkill -9 -f "yosys -p"
```

之后队列会自动跑 `062`（门级录制，2 万周期窗口）。

### 2.3 门级录制（已定位 4 个层次的问题，仍未打通）

按发现顺序：

1. 包里的 `sim.vcd` 只有 211 KB / 0 事件 → 因为 VCD dump 被 `sim_trace` 门控（**判断错误**）
2. 改 `veril.cpp` 强制 dump → 仍不增长
3. 继续查，发现真正原因：**`litex_sim_tracer_dump()` 在整个 LiteX 里从未被调用**，
   `sim.c:190` 调的是 `litex_sim_dump()`，而 `sim_init.cpp` 里这个函数是空的
4. 把 `litex_sim_dump()` 改为调用 tracer → VCD 从 0.2 MB 长到 0.3 MB 后**再次停住**
   （Verilator 的 VCD 缓冲没有随周期推进刷新）

四次尝试各耗 25 分钟以上，每次都是新的底层问题，因此**暂停**。
下一步方向：不用 VCD，改为在 `litex_sim_dump()` 里直接读 `Vsim_sim` 的成员
（`__PVT__build_soc_coursesimsoc_sdram_dfi_p0_*`）写紧凑轨迹——内部信号已确认可访问。

`062` 会：
1. 把 VCD 窗口改成 2 万周期（`sim_init.cpp` 里 `200000000L`）
2. 重编 `sim_init`（约 1 分钟）
3. 运行仿真器产出 `sim.vcd`（应该只有几十 MB）

如果还是卡 IO，改写成更小的窗口（`20000000L` = 2 千周期）先跑通流程。

## 三、剩余提分路径

| 路径 | 分值 | 需要什么 | 状态 |
|---|---|---|---|
| **门级 4 格** | **+8** | 轨迹录制打通 → 1000 题回放（约 9 小时） | 🔄 卡在录制 |
| GPU 副作用 | +1 | GPU 单元 STA（`gate/run_sta_lane.sh`） | ⏳ 排队 |
| 晋升 | +4 | 整芯片布线（缺 37 宏视图 + 真实 LIB） | ❌ 放弃 |
| Nano | +14 | 真实会话源码 | ❌ 包里没有 |

**现实天花板：87 分**（78 + 门级 8 + GPU 副作用 1）。

## 四、常用命令

```bash
# 启动执行队列
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
nohup bash agent_run.sh > .agent/watcher.log 2>&1 &

# 启动自愈守护（cron 起不来时手动跑）
sudo service cron start

# 看队列
ls .agent/queue/*.sh

# 看某任务结果
cat .agent/queue/<编号>-<名字>.out

# 块级综合 + STA 一键复现
bash gate/run_sta.sh

# 门级网表编译
bash gate/run_gate_compile.sh
```

## 五、诚实的一句话

**这套交付的真实水平是 78 分**：CPU/GPU 两个平台的优化与正确性都做扎实了（这是 60 分的大头），
门级与物理因为交付包缺件和工具链问题没能完成，报告里逐条写清了原因。
把它当作"一份诚实的、能被复核的工程记录"，比硬凑 90 分更站得住。
