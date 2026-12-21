from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
old = "### 卡住的\n\nPower routing："
add = """### 签核与门级回放（2026-12-16 晚，已完成部分）

| 项 | 值 |
|---|---|
| 布线后 Setup WNS | **+0.9015 ns（MET）** |
| 布线后 Hold WNS | **+0.0066 ns（MET）** |
| DRC | **0** |
| 面积 | 128,671 µm²（26%）|
| 门级回放（布线后网表）| **684 拍 checked，0 失配**（从第 1 拍起：第 0 拍是时钟沿前的复位态）|

过程中修的两个问题（已记入日志）：
1. OpenROAD 把常量 net `one_` 标成 POWER → TritonRoute 拒绝；在网表里插入 `conb_1` tie cell 解决。
2. 门级回放一开始 8 失配：tb_lane 的 8 拍 warmup 没 dump，轨迹看不到那段输入历史 → 给 tb 补 dump 后变 0 失配（1 个第 0 拍失配是时钟沿前状态）。

### 还差
"""
if '### 卡住的' in t and '### 签核与门级回放' not in t:
    i = t.index('## C.22 GPU D.2')
    seg = t[i:]
    seg = seg.replace('### 卡住的\n\nPower routing：', add + '\nPower routing：', 1)
    t = t[:i] + seg
t = t.replace("3. **GPU 集成延迟**：`VX_alu_muldiv` 里 lane 的延迟 1 → 19；`LATENCY_IMUL`（3）与 w8a8 结果路径要对齐 —— 还没改",
              "3. **GPU 集成延迟**：`VX_alu_muldiv` 里 lane 的延迟 1 → 19；`LATENCY_IMUL`（3）与 w8a8 结果路径要对齐 —— **还没改**（Vortex 的 mul 流水要配合）")
p.write_text(t, encoding='utf-8')
print('C.22 updated')
