#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'PY'
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
p = ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v'
t = open(p, errors='ignore').read()
if 'assign one_ = 1\'b1;' not in t:
    i = t.rfind('\nendmodule')
    t = t[:i] + "\n  assign one_ = 1'b1;  // OpenROAD round-trip left the VX_RAM_D wren tie net undriven\n" + t[i:]
    open(p, 'w').write(t)
    print('added one_ tie')
else:
    print('one_ tie already present')
PY
bash .agent/gatesim_compile_vortex.sh > /dev/null 2>&1
echo "compile rc=$?"
tail -1 gate/logs/vortex-gatesim-compile.log | cut -c1-120
bash .agent/short_trace_400.sh 2>&1 | tail -8
