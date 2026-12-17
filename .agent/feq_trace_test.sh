#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
GW=$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
cd "$GW" || exit 1
cp sim_init.cpp.orig sim_init.cpp
cd "$ROOT" || exit 1
python3 .agent/patch_feq_trace.py || exit 1
cd "$GW" || exit 1
timeout -k 10 900 make -C obj_dir -f Vsim.mk Vsim > /tmp/feq_relink3.log 2>&1
echo "relink_rc=$?"
if ! [ -x obj_dir/Vsim ]; then tail -3 /tmp/feq_relink3.log; exit 1; fi
rm -f soc_trace.txt
timeout -k 5 20 ./obj_dir/Vsim < /dev/null > /tmp/feq_run_short.log 2>&1
echo "sim_rc=$? (124=timeout expected)"
ls -l soc_trace.txt | cut -c1-60
cp soc_trace.txt "$ROOT/gate/soc/soc_trace_short.txt"
cd "$ROOT" || exit 1
python3 - <<'EOF'
from pathlib import Path
src = Path('gate/soc/soc_trace_short.txt')
dst = Path('gate/soc/soc_trace_20k.txt')
N = 20000
out = []
for line in src.open():
    if line.startswith('L '):
        out.append(line); continue
    parts = line.split()
    if len(parts) >= 2 and parts[1].isdigit():
        if int(parts[1]) <= N:
            out.append(line)
        else:
            break
out.append(f'E {N+1}\n')
dst.write_text(''.join(out))
print('trace lines', len(out), 'last', out[-2][:60].strip() if len(out) > 1 else '')
EOF
rm -rf gate/out-soc20k && mkdir -p gate/out-soc20k
cd "$ROOT/gate" || exit 1
timeout -k 10 600 "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc2/program.txt" \
  "$ROOT/gate/work/program-soc2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  "$ROOT/gate/out-soc20k" --mismatch-log 5 2>&1 | tail -6
