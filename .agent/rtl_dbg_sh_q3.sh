#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate || exit 1
python3 - <<'PY'
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/tb_vec_mmio_dbg.cpp')
t = p.read_text()
old = "            unsigned s = 0; for (int b = 0; b < 9; b++) s |= ((unsigned)(top.rootp->w8a8_mmio__DOT__u_q511__DOT__shift_s0[b] & 1)) << b;\n"
new = "            unsigned s = (unsigned)(top.rootp->w8a8_mmio__DOT__u_q511__DOT__shift_s0) & 0x1ff;\n"
if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print('fixed shift_s0 access')
PY
rm -rf pub_dbg_obj
verilator --cc --exe --build -Wno-fatal -Wno-lint --public-flat-rw --top-module w8a8_mmio \
  -Mdir pub_dbg_obj -CFLAGS "-O2" \
  ../sources/shared/rtl/w8a8_mmio.sv ../sources/shared/rtl/int32_scale_to_q5_11_pipe.sv \
  ../sources/shared/rtl/fp32_scale_check.sv ../sources/shared/rtl/q22_requantize_int8_pipe.sv \
  tb_vec_mmio_dbg.cpp -o tb_dbg > /tmp/tbdbg_build.log 2>&1
echo "build rc=$?"
tail -2 /tmp/tbdbg_build.log
if [ -x pub_dbg_obj/tb_dbg ]; then
  ./pub_dbg_obj/tb_dbg ../cpu/vectors/tb_vec.hex /tmp/dbgdump.txt 2>&1 | grep -E "RTLDBG|vectors=" | head -14
fi
