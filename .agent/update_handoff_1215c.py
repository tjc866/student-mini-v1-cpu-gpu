"""HANDOFF 追加：时序优化结果 + 教训 + 下一步。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# 2026-12-15 傍晚：时序优化（7级除法）+ git 事故与恢复

## 时序优化结果（提交 3077158 / 1fc38db / 04f0be8）

| 指标 | 旧（81位组合除法）| 新（7级恢复除法）|
|---|---:|---:|
| 综合单元数 | 49,062 | **17,965** |
| 面积 | 306,444 µm² | **95,734 µm²** |
| Setup WNS | −526.86 ns | **−50.26 ns** |
| 关键路径 | 506 级 / 535.86 ns | **103 级 / 59.26 ns** |
| DRC | 0 | **0** |
| 布线时间 | 2h09 | 52 分钟 |

- RTL: `sources/shared/rtl/q22_requantize_int8.sv`（7 级除法 + 溢出先判 + RNE）
- 验证：4741 条向量 → 4727 checked / 0 mismatches PASS
- 合成/布线脚本：`gate/pnr/final_route.tcl`
- 结果：`gate/pnr/timing_final_max.rpt`、`drc_final.rpt`、`unit_final.v`
- **还差**：WNS −50.26 ns（需再压缩 5 倍，或把除法拆成 2 个周期）

## ⚠️ git 事故（务必记住）

**并发 git + 删索引 == 提交变成删除全部文件**

原因链：
1. 两次启动 watcher → 队列脚本并发执行
2. 同时 git add/commit → `.git/index.lock` 冲突
3. 排错时执行了 `rm -f .git/index`（**错！**）
4. 空索引 commit → 提交里"删除 3850 个文件"
5. 多个 `git reset --hard` 撞锁卡住

**恢复办法**（已验证有效）：`git reset --mixed 540013b`（**不动工作区**）

**以后禁止**：
- 不要 `rm .git/index`（只删 `.lock`）
- 不要同时跑两个 watcher（启动前 `pkill -f agent_run.sh`）
- 不要并发 git 命令
- 回滚用 `reset --mixed`（不用 `--hard`）

工作区文件**从未真正删除**（磁盘一直在）——坏的只是 git 记录。

## 当前状态

- 唯一 watcher 在跑（PID 505 左右）；队列 `.agent/queue/*.sh` 自动执行（不用审批）
- 最新 HEAD：`04f0be8`，3858 个文件
- 剩余工作：**把关键路径 59 ns 压到 <10 ns**（或加周期）→ D.2 的 4 分；
  以及 A2 全芯片网表 / A3.5 / D.4 GPU 小模型。
"""
if "git 事故（务必记住）" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
