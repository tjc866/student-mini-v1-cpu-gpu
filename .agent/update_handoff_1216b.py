"""HANDOFF：D.2 门级回放定位（D/Q 不一致）状态。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
new = """

---

# D.2 门级回放定位进展（提交 e7044ef 之后）

## 关键观测（7307 周期，向量 op=0 value=32767 scale=0x37800000）

| 信号 | 门级值 | 备注 |
|---|---|---|
| `scale_q` | 0x37800000 | ✓ 输入正确 |
| `\\u_q511.shift_s0`（组合 = exp−139）| **0x1E4** | ✓ 正确（−28）|
| `\\u_q511.sh_q[0]`（寄存器 Q）| **0x80** | ✗ 应为 0x1E4 |

用 saifmap 的 net 号直接 dump 验证过（Q 网 18494..18518 = 0x80；D 网 690,10078,9365,... = 0x1E4）：
**D 输入正确、时钟叶子网在翻转（TC=417217）、复位网正确，但 Q 只锁了 bit7。**

## 已排除

- gatesim 解析 `assign` 别名（布线后网表只有 1 个 assign，undriven 0，仍同失配）
- 网表连线错误：`_29932_` D=`shift_s0[0]`、Q=`sh_q[0][0]`；链 `_29923_` D=`sh_q[0][0]` → Q=`sh_q[1][0]` ✓
- flop 不翻转（SAIF TC≈3600）、时钟网没翻转（TC=417217）

## 下一步可能方向

1. **验证 RTL 同一时刻的 `sh_q[0]` 是否也是 0x80**（用 Verilator `--trace` VCD 或 `--public-flat-rw` 导出内部信号）
   - 如果 RTL 也是 0x80 → 那不是 bug，是我的期望值算错了（那就继续往上游找真正差异）
2. 检查 gatesim 对 `dfrtp_1` 的 flop 模型（liberty `ff` 组：clocked_on/next_state/clear）
3. 检查该 flop 的 Q 网是否被其他单元驱动（多驱动）——已看：只有 2 处连接（Q 出、D 入）

## 工具

- `gatesim`：`GS_DUMP_FROM`/`GS_DUMP_TO`/`GS_DUMP_NETS`（net 号逗号分隔）
- 已有脚本：`.agent/gatesim_dbg7.sh`（区间 dump）、`chk_shq.sh`（net 映射）、`chk_dnet.sh`
- 布线后网表的 saifmap：`gate/unit-program-pipei/saifmap.txt`（`I <inst>` → `P Q <net>`）
- `sh_q[0]` 9 个 flop：`_29932_`..`_29940_`；Q 网 18494,18497,...,18518；D 网 690,10078,9365,9367,9368,9370,9372,9374,698
"""
if "D.2 门级回放定位进展" not in t:
    t = t + new
    p.write_text(t, encoding="utf-8")
    print("HANDOFF updated")
else:
    print("already")
