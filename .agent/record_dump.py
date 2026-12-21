"""记录端口 dump 的成功与时间分析。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
add = """

### 7.5 端口 dump 已成功（2026-12-13 16:00）

`sim_init.cpp` 改成"每周期导出顶层端口值"后，运行 60 秒得到：

```
ports.dump   6.6 MB / 40,470 行
每行格式（空格分隔）：
  cycle
  sim_trace serial_sink_data serial_sink_valid serial_source_ready
  serial_sink_ready serial_source_data serial_source_valid
  act_n cas_n cke cs_n odt ras_n rddata_en reset_n we_n wrdata_en address bank
  rddata(128b hex) wrdata(128b hex) wrdata_mask(hex)
  rddata_valid
```

**信号名注意**：DFI 信号分散在四个前缀下，别用错：

| 信号 | 成员名前缀 |
|---|---|
| address/bank/cas_n/cs_n/ras_n/we_n/rddata_en/wrdata_en | `..._sdram_dfi_p0_` |
| act_n/cke/odt/reset_n/wrdata/wrdata_mask | `..._sdram_master_p0_` |
| rddata / rddata_valid（从 DRAM 回来的） | `..._sdram_ext_dfi_p0_` |
| csr 侧的同名信号 | `..._sdram_csr_dfi_p0_` |

### 7.6 时间账（重要，决定能做到哪一步）

| 项 | 数值 |
|---|---|
| 带 dump 的仿真速度 | 约 **675 周期/秒** |
| 1000 题需要 | 4,500 万周期 |
| 录完整轨迹 | **约 18.5 小时** |
| gatesim 回放（1,358 周期/秒） | 9 小时 |
| **合计** | **约 27 小时** |

**结论**：完整 1000 题门级需要约 27 小时连续计算。
若时间不足，折中方案是"跑 1–2 个用例"（约 5 万周期，1.5 小时录制 + 1 小时回放），
能证明门级流水线打通且逐周期一致，但不满足 1000 题的完整口径。

### 7.7 下一步（接手时从这里开始）

1. 写 `gate/dump2trace.py`：把 `ports.dump` 转成 gatesim 轨迹
   （`L C/I/O port width` + `I cycle hex` / `O cycle hex` + `E cycle`）
2. 用 `gate/run_gate_compile.sh` 已生成的 program.txt 跑 gatesim
3. 比对 `O` 行与 gatesim 的计算结果（`gatesim.json` 里的 mismatched_cycles）
4. 若一致 → 录更长的窗口 → 逐步扩到 1000 题
"""
if "端口 dump 已成功" not in t:
    t = t + add
p.write_text(t, encoding="utf-8")
print("已记录")
