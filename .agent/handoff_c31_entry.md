
## 追加：A3.5 GPU 补齐 —— 整颗 Vortex 布线后网表上 NanoChat tokens 复现（2026-12-29 23:00）

- **目标**：A3.5「回答来自 RTL 仿真，并在布线后网表上复现，token 相同」的 GPU 侧。
- **根因（为什么之前对不上）**：不加 `-DSYNTHESIS` 的 RTL 仿真走 `VX_sp_ram`/`VX_dp_ram` 的**非综合分支**，
  与综合网表（`ifdef SYNTHESIS` 的 `g_sync/g_bram/g_lutram/g_async` 分支）**不是逐拍等价的**：
  同一会话总周期 15,628,826（默认）vs 15,681,958（`-DSYNTHESIS`），差 53,132 拍；表现是网表在每次分支重定向处晚 2 拍（第一处 1728 vs 1730）。
- **做法**：`CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DVX_W8A8_DUMP -DVX_PORT_TRACE -DSYNTHESIS"` 重编 rtlsim（不加 `-DASIC`，RAM 保持行为级），
  重录 NanoChat 轨迹（15,682,686 拍，594,467 事件），再用 gatesim 回放（`--qualify .agent/vortex_qualify.txt`）。
- **结果**：布线前 `gate/out-syn-pre/gatesim.json` 与布线后 `gate/out-syn-routed/gatesim.json` 均
  `cycles=15,682,686 checked=15,682,686 mismatched=0 races=0`；tokens **67 73 58 30 68 8 4**（三种配置相同：RTL 默认 / RTL+SYNTHESIS / 网表）。
- **网表往返修复**（此前为查 2 拍差异做的）：41 个 RAM 引脚（`repair_routed_ram_pins.py`）、4,414 个常量绑定位（`remap_const_by_conn.py`）、
  无驱动 `one_` 网（`fix_one_net.sh`：VX_RAM_D 的 wren 常量被换成 `one_` → `assign one_ = 1'b1`）。
- **文档**：`cpu/REPORT.md` 加 **§C.31**（+ A3.5 表行、§C.27/§C.28/§C.30 的"整颗 GPU 网表不存在/不做"已改为"2026-12-29 已补"）；
  `优化最终报告-技术交底书.md`、`交付说明.md` 更新。桌面 `yangcheng/` 精简副本 + `yangcheng.zip` 已同步（HEAD 写成新提交）。
- 口径同 §C.30.2：整颗 Vortex 布线后网表是**全局布线功能级**（`-allow_congestion`、未做 detailed route/CTS/STA；RAM 宏为自写近似 LEF/LIB）。
