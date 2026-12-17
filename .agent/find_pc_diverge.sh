#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
GW=$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
cd "$ROOT" || exit 1
python3 .agent/patch_feq_rtldbg3.py
cd "$GW" || exit 1
timeout -k 10 900 make -C obj_dir -f Vsim.mk Vsim > /tmp/feq_relink6.log 2>&1
echo "relink_rc=$?"
timeout -k 5 15 ./obj_dir/Vsim < /dev/null 2>&1 | grep -a 'RTLDBG' > /tmp/rtlpc.txt
grep -a 'RTLDBG' /tmp/rtlpc.txt | awk '{print $2, $3}' | head -8
echo "--- gatesim pc ---"
cd "$ROOT" || exit 1
IDX=$(awk '{print $2}' /tmp/pcids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-pc4 && mkdir -p out-pc4
GS_DUMP_FROM=0 GS_DUMP_TO=4300 GS_DUMP_NETS="$IDX" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-pc4 2>&1 | grep -a '^DUMP' > /tmp/gpc.txt
python3 - <<'EOF'
bits = {}
for line in open('/tmp/pcids.txt'):
    b, i = line.split(); bits[i] = int(b)
rows = {}
for line in open('/tmp/gpc.txt'):
    t = line.split()
    cyc = int(t[1]); pc = 0
    for tok in t[2:]:
        if '=' not in tok: continue
        i, v = tok.split('=')
        if i in bits and v == '1': pc |= (1 << bits[i])
    rows[cyc] = pc
rtl = {}
for line in open('/tmp/rtlpc.txt'):
    t = line.split()
    if len(t) > 3 and t[1] in ('0','100','200') or (len(t) > 3 and int(t[1]) % 100 == 0):
        rtl[int(t[1])] = t[2]
first = None
for c in sorted(rows):
    if c % 100 != 0: continue
    g = rows[c]
    r = rtl.get(c, '')
    if r and int(r.split('=')[1], 16) != g:
        first = c; print('first divergence at', c, 'rtl', r, 'gatesim', hex(g)); break
if first is None:
    print('no divergence at multiples of 100')
EOF
