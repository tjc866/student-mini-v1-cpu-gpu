"""更新 HANDOFF：本次按清单补写的内容 + 剩余工作。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")

new = """

---

# 按《数字集成电路设计与分析》评分清单补写（2026-12-15）

## 本次补的（已提交）

| 清单项 | 补了什么 | 提交 |
|---|---|---|
| **B1.1** 关键路径手算 | 逐级对照：506 级、STA 365.70 ns、手算 (p+g·h)τ = 431.34 ns（τ=20ps）；路径平均扇出 24.31、最大 280 | `cf66cff` / `23fd959` |
| **B1.2** Elmore | 1 mm met1 = 157 ps、met2 = 1.06 ps（用 LEF 的 R/C + 布线长度）；**缺 SPEF 对照** | `cf66cff` |
| **B1.3** 功耗 | SAIF 翻转率 α=0.00473；report_power 实测 **1.402 mW**；手算开关项 0.341 mW（差 −19%） | `86f0505` |
| **B1.4** 偏差 | 手算 vs STA 差 0.3%，来源=扇出分布（最慢 5 级 h≈25~99） | `cf66cff` |
| **B2** 取舍 | MMIO vs 改 CPU 核的对比；**预测环节如实标明"没做"** | `cf66cff` |
| **B3** 条件 | setup/hold/recovery 方程、1.8V/25℃/tt/100MHz、正确性论证 | `cf66cff` |
| **A3.4** 讲清原因 | 106 字词表 / 11,344 参数 / 训练 718 题 / 天气题只在测试集 | `cf66cff` |
| **A3.2** 开放问题 | 验证集 8 题全部合理回答；词表外问题（根号5/股市/发明）→ UNK → 答非所问但不编造 | `60a8af9` |

## 工具/命令（今天新增）

- **WSL 可直接跑**（需用户批准一次）：`wsl -e bash -c "..."`，或启动 watcher 后排队
- watcher 已起：`nohup bash agent_run.sh > .agent/watcher.log 2>&1 &`
- 新增脚本：`.agent/b11_stage_compare.py`、`fanout_stats.py`、`saif_activity.py`、
  `open_q_nano2.py`、`open_q_unk.py`、`add_*.py`
- **Nano 权重**：`sources/build/student-mini/native-nano/87639.../ptq.npz`
- **Nano 词表**：`sources/scripts/train_student_mini_nano.py` 的 DOMAINS（106 字）
- **缺模块**：`soc_ai_labs.deepseek_v32` 不存在但被 import → 注入 stub 即可

## 还没补的（剩余）

| 项 | 满分 | 状态 | 做法 |
|---|---:|---|---|
| **A2 四处测试** | 16×0.7→×1 | 缺两个网表（优化前/后的布线后网表）2000 题 | 全芯片门级跑 1000 向量（很慢）|
| **A3.5 真实执行** | 2 | 只有 RTL，缺布线后网表 | 需要先完成布线 |
| **D.2 有效晋升** | 4 | WNS −357 ns、DRC 未收敛 | 需改 RTL（把 81 位组合除法流水线化）+ 重跑 1000 题验证 |
| **D.4 GPU 小模型** | 2 | GPU 侧无基线/优化对照 | 跑 GPU 的 Nano 基线 vs 优化 |
| **B1.2 抽取后延时** | 1 | 缺 SPEF | 布线完成后 `extract_parasitics` |
| **B2.1/B2.2 先预测** | 4 | 没做（如实写明）| 必须重做一次"先写预测再改" |
| **A4.1 一键脚本** | 1 | 部分 | 写一条命令跑完全部验证 |

## 布线现状（昨晚）

- 35% 利用率：第一遍 38 min，优化 1 轮后卡在 30%（61k 违例）被超时杀死
- 25% 利用率：第一遍 24 min，第 2 轮优化 33,630 违例；因电脑关机中断
- 脚本：`gate/pnr/long.tcl`（25% 利用率、`-droute_end_iter 20`）
- **需要重跑**：`gate/pnr/u25.tcl` 或 `long.tcl`，约 30–60 分钟
"""
if "评分清单补写（2026-12-15）" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF 已更新")
else:
    print("已存在")
