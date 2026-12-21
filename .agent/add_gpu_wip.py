from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')

old = ("2. **GPU 侧（`w8a8_lane`）没有流水线化**：其布线后 STA 仍是 −350.90 ns（`gate/pnr/gpu_timing_max.rpt`），\n"
       "   因此 **D.2 只有 CPU 那 2 分**。")
new = ("2. **GPU 侧（`w8a8_lane`）流水线化进行中**：RTL 已改成流水（q5_11 9 拍 / q22 19 拍对齐），"
       "4741 条向量 RTL 0 失配；但 **P&R 未完成**（OpenROAD 把常量 net `one_` 标成 POWER → DRT-0305），"
       "因此 GPU 的布线后签核仍停在旧版 −350.90 ns → **D.2 目前只有 CPU 那 2 分**。详见 §C.22。")
assert old in t
t = t.replace(old, new, 1)

old_row = "| D.2 | 有效晋升 | §C.18（CPU）；§8 第 2 条（GPU 未做）| CPU：RTL+布线后网表全对、Setup **+0.9357** / Hold **+0.0066** / DRC **0**；**GPU：`w8a8_lane` 未流水线化，WNS −350.90** | **CPU 2 + GPU 0** |"
new_row = "| D.2 | 有效晋升 | §C.18（CPU）；§C.22（GPU 进行中）| CPU：RTL+布线后网表全对、Setup **+0.9357** / Hold **+0.0066** / DRC **0**；**GPU：RTL 流水已过 4741 向量，P&R 未完成（WNS 旧版 −350.90）** | **CPU 2 + GPU 0** |"
assert old_row in t
t = t.replace(old_row, new_row, 1)

sec = r"""
## C.22 GPU D.2：把 `w8a8_lane` 也流水线化（**进行中**）

**目标**：GPU 的 `w8a8_lane` 原来是**组合算术**（59 ns 路径，WNS −350.90 ns），
要拿 GPU 的 D.2 就得流水线化 + 重新签核 + 门级回放。

### 已完成的

| 步骤 | 结果 |
|---|---|
| 改 `w8a8_lane` 用流水线版原语 | `int32_scale_to_q5_11_pipe`（9 拍）+ `q22_requantize_int8_pipe`（19 拍）；q511 输出再延迟 10 拍 → **两条路对齐 19 拍** |
| valid 修正 | 两个流水原语的 `valid_o` 复位后恒为 1（不能用）→ 改成 `in_valid_i` 延迟 19 拍 |
| RTL 验证 | **4741 条向量 0 失配**（`bash gpu/run.sh`）|
| 综合 | 16,457 cells（`gate/variants/w8a8_lane_pipe.v`）|
| gatesim 编译 | nets 20,907 / elements 18,700 / flops 2,088 |
| 门级回放（综合网表）| 671 周期 **8 失配**（63 条 `assign` 别名 → 16 undriven；CPU 那轮同现象，布线后网表会解析掉）|

### 卡住的

Power routing：

```
[ERROR DRT-0305] Net one_ of signal type POWER is not routable by TritonRoute.
```

OpenROAD 的 Verilog 读入器给常量 net 起名 `one_` 并标成 POWER → TritonRoute 拒绝。

### 还差

1. 解决 `one_` 常量 net（tie cell / sigtype / 综合侧）→ 跑完 P&R 签核（Setup/Hold ≥ 0、DRC 0）
2. 布线后网表的门级回放（预计 0 失配）
3. **GPU 集成延迟**：`VX_alu_muldiv` 里 lane 的延迟 1 → 19；`LATENCY_IMUL`（3）与 w8a8 结果路径要对齐 —— 还没改
4. GPU 1000 题 RTL 重跑确认 1000/1000

**所以 GPU D.2 这一项目前仍是 0 分**（自评 D = 18，总分约 91–92）。
"""
if 'C.22 GPU D.2' not in t:
    t = t + sec
p.write_text(t, encoding='utf-8')
print('report updated (GPU WIP)')
