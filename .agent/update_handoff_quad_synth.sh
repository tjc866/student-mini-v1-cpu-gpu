#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：全量 gatesim 在跑；grain→quad 合并（LiteX 风格）后 quads 没映射到宏（2026-12-18 01:55）

- **全量 110M 周期 gatesim 已启动**（`gate/out-full`，log `gate/logs/gatesim-full.log`，pid 510，nohup+setsid，timeout 20h）
  - trace 末尾已补 `E 109998624`
  - 20k 预演 0 mismatch（修复后）
- **P&R 前准备**：原始 RTL 综合 26 宏放不进 5200×4600 die（26×0.815mm²=21.2mm² of 23.9mm²）
  - 按作者做法把 16 个 grain 合 4 个 quad（512×32），**用 LiteX 原有风格**（`adr0 <= adr; mem[adr0]` 组合读，write-first），
    脚本 `.agent/grain_merge_litex_style.py`（对当前 cut 生效，16→4）
  - 注意：`.agent/soc_full_synth_orig.sh` 原本第一行会重新生成 cut（`cut_dfi_feq.py`）→ 会把合并覆盖掉，已注释掉
    （不要重新生成 cut！/ 并且文件被 Set-Content 加了 BOM，导致 `#!/usr/bin/env` 首行报错，但脚本仍能跑）
  - **结果**：合并后综合 281,766 cells + **10 宏**（应为 14：7 VexRiscv + 4 quad + sram×2 + tag_mem）
    → 4 个 quad **没被 memory_libmap 映射**（走 memory_map 成 FF 了：+205k cells）→ 待查
    （可能 memory_dff 没吸收 quads 的地址 FF；小实验里 LiteX 风格能吸）
- 下一步：查 quads 为什么没映射（memory_dff 的 "Checking read port address" 日志 / 看是否地址 FF 被 opt 合并）；
  14 宏版 P&R（之前 76,594+18 宏的 P&R 撞 GRT-0116 拥塞）；最后用 P&R 网表重跑 gatesim
EOF
echo ok
