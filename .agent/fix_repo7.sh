#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
python3 - <<'PY'
from pathlib import Path
base = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl')
for name in ('q22_requantize_int8.sv', 'q22_requantize_int8_new.sv'):
    p = base / name
    if not p.exists():
        print('missing', name); continue
    lines = p.read_text().splitlines()
    out = []
    for l in lines:
        if l.strip() == "integer i;":
            continue
        if l.strip().startswith("for (i = 6; i >= 0; i = i - 1) begin"):
            l = l.replace("for (i = 6; i >= 0; i = i - 1) begin", "for (int i = 6; i >= 0; i = i - 1) begin")
        out.append(l)
    # ensure d = '0; after rem2 = '0;
    if not any(x.strip() == "d = '0;" for x in out):
        new = []
        for l in out:
            new.append(l)
            if l.strip() == "rem2 = '0;":
                new.append("    d = '0;")
        out = new
    p.write_text("\n".join(out) + "\n")
    print('patched', name)
PY
echo "=== 检查 ==="
grep -n "^    d = '0;" sources/shared/rtl/q22_requantize_int8.sv
grep -n "for (int i" sources/shared/rtl/q22_requantize_int8.sv
echo "=== 报告里有 6.2g 吗 ==="
grep -c "6.2g 时序优化" cpu/REPORT.md || true
echo "=== 提交 ==="
git add sources/shared/rtl/q22_requantize_int8.sv sources/shared/rtl/q22_requantize_int8_new.sv
git commit -q -m "重新补回 RTL 修复: d='0 + for int i（被并发 reset 退回）" 2>&1 | tail -2
git log --oneline -2
