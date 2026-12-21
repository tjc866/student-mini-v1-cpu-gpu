#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate || exit 1
python3 - <<'PY'
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/tb_vec_mmio_dbg.cpp')
t = p.read_text()
if 'Vw8a8_mmio___024root.h' not in t:
    t = t.replace('#include "Vw8a8_mmio.h"', '#include "Vw8a8_mmio.h"\n#include "Vw8a8_mmio___024root.h"', 1)
    p.write_text(t)
print('include ok')
PY
rm -rf pub_dbg_obj
verilator --cc --exe --build -Wno-fatal -Wno-lint --public-flat-rw --top-module w8a8_mmio \
  -Mdir pub_dbg_obj -CFLAGS "-O2" \
  ../sources/shared/rtl/w8a8_mmio.sv ../sources/shared/rtl/int32_scale_to_q5_11_pipe.sv \
  ../sources/shared/rtl/fp32_scale_check.sv ../sources/shared/rtl/q22_requantize_int8_pipe.sv \
  tb_vec_mmio_dbg.cpp -o tb_dbg > /tmp/tbdbg_build.log 2>&1
echo "build rc=$?"
tail -3 /tmp/tbdbg_build.log
if [ -x pub_dbg_obj/tb_dbg ]; then
  ./pub_dbg_obj/tb_dbg ../cpu/vectors/tb_vec.hex /tmp/dbgdump.txt 2>&1 | grep -E "RTLDBG|vectors=" | head -3
fi
