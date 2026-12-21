"""HANDOFF：D.2 门级失配排查状态 + 下一步。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# D.2 门级回放失配（未解决，2026-12-16 晚）

## 已确认的结论

| 实验 | 结果 |
|---|---|
| RTL 4741 向量（MMIO）| ✅ 0 失配 |
| 综合网表 gatesim × 4741 | ❌ **39,850 失配**（首次周期 950，ack 采样点 1,640 个）|
| 布线后网表 gatesim | ❌ 同样 39,850（不是 gatesim 解析问题）|
| 综合网表 43 个 `assign` 别名（undriven 18）| 经 Yosys 重写不变；布线后网表只有 1 个 assign 且 undriven 0，仍同失配 |
| 单独 q22 pipe 门级 | ❌ 全失配（编译时报 undriven 含 `res[18]`）|
| 门级 SAIF | 寄存器**在翻转**（TC≈2759），流水线在跑但**算出的值不对**（常为 0）|

**判据：编译/仿真链没问题（之前旧设计 gatesim 0 失配），是流水线 RTL 综合后行为与 RTL 不同。**

## 机制线索

- 首个失配：周期 950，RTL `dat_o=0x80000000`（invalid 哨兵），门级 `0x00000000`
- 之后：RTL `dat_o=0x400`（q5_11 路径结果），门级 0
- 门级 ack 周期 `u_rq.inv[18]=0`、`res[18]=0` …… 看起来**两个 pipe 的输出都算成了 0**
- 但 flop 在翻转（SAIF TC≈2759）→ 流水线在跑、只是结果错

## 已准备的调试工具

- `gatesim` 加了环境变量调试：`GS_DUMP_CYCLE=<N> GS_DUMP_NETS=<net,net,...>` → 在周期 N 打印这些 net 的值
  （`sources/tools/gatesim/gatesim.cpp`，重编：`g++ -O2 -std=c++17 -o gate/work/gatesim sources/tools/gatesim/gatesim.cpp`）
- net 编号来源：`gate/unit-program-pipe5syn/saifmap.txt`（`I <inst>` → `P Q <net>`）
  - res[18][0] flop `_29205_` → net **6688**；inv[18] flop `_30680_` → net **117**
  - scale_q[0] `_31090_` → 2802；val_q[0] `_31042_` → 6231
  - sig[3][0] `_30527_` → 1888；rem[3][0] `_30121_` → 1883

## 下一步（建议）

1. 用 GS_DUMP 在**一个正常 op=1 向量**的 ack 周期（如 7307 附近）对比 RTL 内部值（需要 Verilator 侧
   用 `--public-flat-rw` 导出 pipe 内部信号），找第一处不一致的内部节点
2. 或**逐级裁剪**：用最小模块（只 q5_11 pipe / 只 q22 pipe）做 gate 级差分
3. 备选：把 pipeline 的 `for` 循环/数组改写成显式 generate（无循环）再综合对比

## 当前 git

- `346cfe2`（pl_sr + wr 前移；RTL 向量 0 失配；门级失配排查中）
- P&R 结果（v8 版）：`gate/pnr/timing_pipe5i_max/min.rpt`（Setup +0.8344 / Hold +0.0033 / DRC 0）
  但**网表行为≠RTL**，不能算签核通过

## 提醒

- 用户权限已给：**不要每次请求审批**；WSL 直连要 `sandbox_permissions`，会弹审批 → 尽量用队列
  （但 watcher 每几分钟被 init-watcher 重启，长脚本会被打断 → 长任务用 `nohup setsid`）
- 有突破立刻 commit（用户要求）
"""
if "D.2 门级回放失配（未解决" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
