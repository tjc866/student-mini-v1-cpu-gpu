
## 🎉 追加：A3.5 CPU 0 失配（NanoChat 会话在优化后整芯片布线后网表上 token 复现）＋ A3.1/A3.2 GPU 12/12（2026-12-19 00:32）

- **A3.5 CPU**：`gate/out-nano/gatesim.json` → `cycles=9,490,542 checked=9,490,542 mismatched=0 races=0`
  （网表 `gate/pnr/unit_nano.v`（优化后 nano SoC，95,538 cells + 14 宏；12,075,224 µm²、51% util，`-allow_congestion` 有残余拥塞、没做 hold 修复）
  + `unit_nano_fixed.v` 宏引脚还原；程序 `gate/work/program-nano/`：nets 115,345 / elements 106,202 / flops 8,553 / macros 14 / undriven 0；
  轨迹 `gate/soc/soc_trace_nano.txt`（E 9,490,542）来自 RTL "你好呀" 会话（token 23,52,109,4）→ **token 相同**）
- **A3.1 GPU**：12/12（`gate/logs/gpu-nano-12-compare.txt`）
- **A3.2 GPU**：8 验证题+4 词表外题 12/12（`gate/logs/gpu-nano-open-compare.txt`）
- 报告已更新：`cpu/REPORT.md` 新增 **§C.25**（+A3 表 5 行、§C.20 行、行 21/631/1377）；`优化最终报告-技术交底书.md` A3 8→9、自评合计 **98–99**
- **自评：A ≈ 39.0 + B 20 + C 19–20 + D 20 ≈ 98–99**（剩余：A3.5 GPU 1 分，需 Vortex 整芯片网表）
- 剩余"未做"：优化后整芯片（1000 题）签核级网表/物理、A3.5 GPU、SRAM 真 LIB、GPU RQ8
