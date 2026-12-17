#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：内存映射成功（2026-12-17 晚 3，提交 5c8f97e）

- **`memory_dff` 是关键**：VexRiscv 的 cache 读口是**异步**的（RD_CLK_ENABLE=0、RD_CLK=1'x），
  SRAM 宏是同步读 → 直接 memory_libmap 报 "no valid mapping"。
  先 `memory_dff`（把读数据后面的寄存器吸收进读口）→ 读口变同步 → 就能映射。
- my lib `gate/soc/memlib.txt`（4 个 cell：1024×32 / 1024×8 / 512×22 / 128×22，共享时钟 "C" + rden，
  照作者 `cpu_sram_library.txt` 的格式）+ `techmap_macro.v`（4 个 techmap 模块 → 宏实例）
- **结果**：24 个内存 → `$__VOR_1024X32` → techmap → **24 个 `vortex_sp_32x1024_w4` 宏实例**
  （7 VexRiscv cache/tag + 16 data_mem_grain + tag_mem）
  - 注意：128×22 的 tag 也能映射到 1024×32 的 cell（libmap 自己 pad）
  - 选内存要用 `select -add <name>`；**libmap 后选区失效，techmap 前要 `select -clear`**（否则 techmap 不展开）
- 剩 11 个内存走 FF 回退：`sim.sram`（2048×32，**异步读 → 被 FF 回退**，要处理）、`rom`（10422×32）、
  `regfile`（32×32，2 异步读口）、`mem`（17×8）、`storage*`（小，可接受）
- 下一步：sram 的同步读改写（作者 `prepare_student_mini_cpu_storage.py` 的 "recover enabled synchronous
  cache read ports"）；rom（10422×32 → 25 ROM bank 硬化 或 自定义 ROM cell）；然后 `synth`（别用 flat + 无内存映射）
EOF
echo ok
