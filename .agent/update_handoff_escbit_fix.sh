#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 🎉 追加：找到真正根因 —— 转义总线位选 `\name [k]` 的空格（2026-12-18 05:0x）

**`20k 回放 0 mismatch`（cycles=20001 checked=20001 mismatched=0 races=0）！**

- **根因**：Yosys 写出的**转义总线位选是 `\VexRiscv.dBusWishbone_DAT_MISO_regNext [0]`（名字和括号之间有一个空格）**，
  gatesim 编译器 `bits()` 的转义分支只 `strip_name(expr)` → 把 `VexRiscv...regNext  [0]`（带空格）当成**新网名**（net 69938），
  而不是总线位 `VexRiscv...regNext[0]`（net 1635）→ flop 的 Q 连到了 69938，1635 没 driver
  → 结果：CPU 的 `DAT_MISO_regNext` 永远是 0 → 取指拿不到指令 → 级联的这一切
- **修复**（sources/scripts/student_mini_gatesim.py `bits()` 转义分支）：
  转义名 strip 之后先匹配 `(.+?)\s*\[(\d+)(?::(\d+))?\]\s*` → `lsb_first(base, hi, lo)`，再查 `self.buses`
- 之前几处弯路（都验证过、不是根因）：write-first/read-first、ROM 固件、`iBus=dBus` 的 assign（LiteX 共享总线，正常）、
  init 丢失（这个是真 bug、已修）、转义总线整条不展开（真 bug、已修）
- 现在：`gate/work/program-soc-orig2/`（从**原始 RTL 综合网表** `soc_baseline_synth_clean.v` 编译，含 init + 转义修复）
  → 20k 周期 0 mismatch
- 下一步：跑**全量 110M 周期** gatesim（trace 需补 `E 109998624` 行；`gate/soc/soc_trace.txt`），
  然后对 **P&R 后的网表**（`unit_full_fixed.v`，需要重新用原始 RTL 版综合结果跑 P&R，注意 GRT-0116 拥塞）
EOF
echo ok
