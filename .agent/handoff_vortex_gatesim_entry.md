
## 追加：整颗 Vortex 的 gatesim 回放（进行中，2026-12-21 13:0x）

**已完成**
- gatesim 扩展：`sources/scripts/student_mini_gatesim.py`（`macro_shapes()` 支持一文件多模块、Vortex 风格 RAM 形状 → 程序里写 `V` 记录），
  `sources/tools/gatesim/gatesim.cpp`（`V` 记录解析 + 单时钟 read-first RAM 仿真；`GS_DUMP_NETS=ALL` 全 net dump（已缓冲，快）；dump 缓冲）
- `gate/models/vortex_ram_models.v`：5 个 RAM 宏的行为模型（VX_RAM_A..E）
- `sim/rtlsim/rtlsim_shim.sv`：`VX_PORT_TRACE` 端口轨迹段（Vortex 顶层 21 端口，1096-bit I / 1264-bit O）
- 零初始化 Verilator（build/sim/rtlsim/Makefile `--x-initial 0 --x-assign 0`，**临时**；否则 RTL 随机初态对不上 gatesim 全 0）
  → NanoChat 轨迹 `gate/logs/vortex-nano-porttrace0.txt`（15,629,554 拍；594,508 事件；tokens 仍 67 73 58 30 68 8 4）
  → 加 E 后 `gate/logs/vortex-nano-trace0.txt`
- 整颗 Vortex 的 gatesim 程序：`gate/work/program-vortex`（850,534 nets / 749,397 elements / 97,782 flops / 41 macros）
  布线前版本 `gate/work/program-vortex-pre`（867,246 nets）
- 布线后网表的修复（OpenROAD 往返丢东西）：RAM 41 个引脚（`repair_routed_ram_pins.py`）+ 4414 常量（`remap_const_by_conn.py` 等）
  + **`one_` 网（VX_RAM_D 的 wren 接了无驱动的 one_）→ `assign one_ = 1'b1`**（`fix_one_net.sh`）
- qualify 文件 `.agent/vortex_qualify.txt`（mem_req_* 按对应 valid、dcr_rsp_data 按 dcr_rsp_valid）

**状态**
- 前 401 拍：**0 失配**（routed 与 pre 都是）
- 全量 15.6M 拍回放：routed **第一处失配 = 第 1790 拍**（此前 0-1789 一致）；1789/1790 的全 net dump 显示
  **routed == pre（所有 net 相同）** 而 RTL 不同 → **剩余差异不是布线往返问题，是 RTL vs 综合后网表**（两个程序都在 1790 拍
  没有发出 RTL 的第 0 端口请求；RTL：addr 0x8000210000001 / tag 2 / mem_rsp_ready 3；gatesim 的该请求晚约 4 拍）
- 线索：第 1790 拍是 **start 之后第一次 ibus 取指**（icache tag/data 读）→ 怀疑 RAM 宏时序/语义的细微差别
  （RTL 是行为级 `VX_sp_ram` g_sync read-first；综合 -DSYNTHESIS -DASIC 走 `VX_*_ram_asic` 黑盒）
- 未提交的排查脚本都在 `.agent/`；大文件（网表/轨迹）没进 git

**下一步**：对比 RTL 与（pre）网表在 1780-1790 的 icache 路径（tag RAM `VX_RAM_E` / data `VX_RAM_D` 的输入输出），
定位是 RAM 模型语义还是综合差异；修好后跑全量 → 0 失配 → 写 §C.30.3 / 交底书 / 提交。
