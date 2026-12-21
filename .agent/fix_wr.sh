#!/usr/bin/env bash
# 修 w8a8_mmio.sv: 把 wire wr 声明移到使用之前（Yosys 的前向引用问题）。
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - <<'PY'
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/w8a8_mmio.sv')
t = p.read_text()
old_decl = "  wire wr = ack_q && we_q;\n"
if t.count(old_decl) != 1:
    print('decl count', t.count(old_decl)); raise SystemExit(1)
t = t.replace(old_decl, "", 1)
anchor = "  // ---- 流水线启动计数：寄存器（0..3）被写后，等流水线出结果 ----\n"
assert t.count(anchor) == 1
t = t.replace(anchor, "  wire wr = ack_q && we_q;\n\n" + anchor, 1)
p.write_text(t)
print('moved wire wr above pl_cnt')
PY
grep -n "wire wr" "$ROOT/sources/shared/rtl/w8a8_mmio.sv"
