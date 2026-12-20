
## 追加：C.1 五分档 Q4.12 换格式 —— 补了 RTL 级验证（2026-12-20 08:4x）

- 原来 §C.16 的 Q5.11→Q4.12 只有 Python 模型；现在加了 **RTL 变体**：
  `cpu/q412_rtl/int32_scale_to_q4_12.sv`（= `sources/shared/rtl/int32_scale_to_q5_11.sv` 的
  `shift = shift - 139` → `- 138`、饱和界 `[-16384,16383]`）
- `cpu/q412_rtl/tb_q4_12.sv`（Verilator 5.040，同一个 4741 向量 `cpu/vectors/tb_vec.hex`）跑 `op=0, st=0` 的 1373 条
  → 输出 `cpu/q412_rtl/q412_rtl_out.txt`
- 对照精确整数参考（`.agent/q412_prep.py` 的 `q412_exact`）：**1373/1373 一致**；与 Q5.11 golden 关系：
  **非饱和区 144 对 / 24 错（舍入平局）、饱和 1205 条（Q5.11 为 0）** —— 与 Python 模型**完全相同**
- 报告：§C.16 尾部加“**2026-12-20 补：RTL 级也验证了**”；C.23 六档表 C.1 行更新；交底书 C.1 行加 RTL 变体
- 脚本：`.agent/q412_prep.py`（生成变体/tb/参考）、`.agent/run_q412.sh`（编译+跑）、`.agent/q412_compare.py`（对比+统计）
