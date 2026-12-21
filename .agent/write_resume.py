"""写一个「新会话从这里开始」的段落。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
add = """

---

# ⚡ 新会话从这里开始（2026-12-13 23:45 更新）

## 当前正在进行的事：OpenROAD 编译

**目标**：拿到 `bin/openroad`，解锁布局布线 → 门级 + 物理签核（约 14 分）。

**状态**：编译约 70%+，正在后台跑：

```bash
# 查看进度
tail -3 gate/logs/openroad-j2.txt
tail -3 gate/logs/openroad-j2-raw.log

# 看二进制是否生成
ls -lh sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad
```

**已经解决的三道坎**（都在 `gate/logs/` 有记录）：

| # | 问题 | 解法 |
|---|---|---|
| 1 | `-lzstd` 找不到 | `export LIBRARY_PATH=/usr/lib/x86_64-linux-gnu:...` |
| 2 | 测试程序 spdlog/fmt ABI 冲突 | 只编 `openroad` 主目标，跳过 `TestCFileUtils` |
| 3 | **LTO 链接 OOM**（WSL 只有 7 GB） | `-DCMAKE_INTERPROCEDURAL_OPTIMIZATION=OFF` |
| 4 | `-j4` 编译重型文件仍 OOM | 改 **`-j2` + nohup 后台** |

**关键参数（下次直接用）**：

```bash
cd sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build
export LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:/lib/x86_64-linux-gnu:$LIBRARY_PATH"
make -j2 openroad          # 不要 -j4，会 OOM
```

**成功后第一件事**：

```bash
bin/openroad -version
# 然后用它读网表验证
bin/openroad -no_init -exit <<< 'read_verilog /mnt/d/.../physical/cpu/top/6_final.v; puts OK'
```

## 已完成、可交付的部分（91 分材料）

| 项 | 结果 | 证据 |
|---|---|---|
| CPU 算子加速 | **1.324×**，1000/1000 零回退 | `cpu/evidence/run-optimized-v2/` |
| GPU 算子加速 | **1.178×**，1000/1000 | `gpu/evidence/ops-*.txt` |
| Nano CPU | **12/12 会话全通** | `gate/logs/nano-final-12.txt` |
| Nano GPU | token 与 CPU 逐位一致 | `tests/regression/nano/` |
| Nano 硬件对照 | **P3 2.01×**、会话 1.083× | `gate/logs/nano-hardware-compare.txt` |
| 块级 STA | CPU 32.9 万 µm²/−356 ns；GPU 32.3 万 µm²/−351 ns | `gate/logs/` |
| 报告 | §0–§11 + 附A/附B，无自评分数 | `cpu/REPORT.md` |
| 交付入口 | `交付说明.md` | — |

**最新提交**：`445a801`（`git log --oneline -5` 可查）

## 门级为什么不做了（结论已写入报告 §6.1）

包内网表 `physical/cpu/top/6_final.v.gz` 的 DFI 端口是**常量/时钟缓冲**
（`conb_1 (.HI(act_n))`、`clkdlybuf (.X(cs_n))`），且其 ROM 烧的是交付版 BIOS，
与我们的测试镜像不是同一固件。**候选设计的门级必须重新综合 + P&R**——
这正是 OpenROAD 的作用。

## 下一步优先级

1. **等 OpenROAD 编完**（约 00:30）
2. 用 OpenROAD 综合我们的 RTL → 得到候选网表 → 门级比对（+8）
3. 布局布线 + 时序签核 → 晋升（+4）
4. 若物理走不通，退回打磨报告与答辩
"""
if "新会话从这里开始" not in t:
    t = t + add
p.write_text(t, encoding="utf-8")
print("已写入新会话入口")
