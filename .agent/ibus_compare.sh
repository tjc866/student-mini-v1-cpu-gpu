#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
GW=$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
cd "$ROOT" || exit 1
python3 .agent/patch_feq_ibus.py || exit 1
cd "$GW" || exit 1
timeout -k 10 900 make -C obj_dir -f Vsim.mk Vsim > /tmp/feq_relink7.log 2>&1
echo "relink_rc=$?"
grep -iE ' error' /tmp/feq_relink7.log | head -3
timeout -k 5 15 ./obj_dir/Vsim < /dev/null 2>&1 | grep -a 'RTLDBG' | grep -aE 'RTLDBG (1[4-9][0-9]|20[0-9]|210) ' > /tmp/rtlibus.txt
head -5 /tmp/rtlibus.txt | cut -c1-160
echo "--- gatesim ibus ---"
cd "$ROOT" || exit 1
python3 - <<'EOF'
from pathlib import Path
names = {}
for line in open('gate/work/program-soc-orig2/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[1].strip()] = p[0]
want = {}
for n, i in names.items():
    if 'build_soc_coursesimsoc_ibus_' in n or 'VexRiscv.iBusWishbone_' in n:
        want[n] = i
Path('/tmp/ibusids.txt').write_text('\n'.join(f'{n} {i}' for n, i in want.items()))
print('ibus nets:', len(want))
EOF
IDS=$(awk '{print $2}' /tmp/ibusids.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-ibus && mkdir -p out-ibus
GS_DUMP_FROM=140 GS_DUMP_TO=210 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-ibus 2>&1 | grep -a '^DUMP' > /tmp/gibus.txt
python3 - <<'EOF'
names = {}
for line in open('/tmp/ibusids.txt'):
    n, i = line.split(); names[i] = n
def show(path, n=None):
    rows = []
    for line in open(path):
        t = line.split()
        cyc = t[1]
        d = {names.get(i, i): v for i, v in (tok.split('=') for tok in t[2:] if '=' in tok)}
        adr = 0
        for nm, v in d.items():
            if nm.endswith('ibus_adr]') or nm.endswith('ibus_adr]') or 'ibus_adr[' in nm:
                pass
        rows.append((cyc, d))
    return rows
for line in open('/tmp/gibus.txt'):
    t = line.split()
    cyc = int(t[1])
    if cyc not in (150, 160, 180, 200, 210): continue
    d = {names.get(i, i): v for i, v in (tok.split('=') for tok in t[2:] if '=' in tok)}
    adr = 0
    for nm, v in d.items():
        if 'ibus_adr[' in nm:
            adr |= (int(v) << int(nm.rsplit('[',1)[1].rstrip(']')))
    keys = [k for k in d if k.endswith('ibus_stb') or k.endswith('ibus_cyc') or k.endswith('ibus_ack') or k.endswith('ibus_we')]
    print('gatesim', cyc, 'adr=%08x' % adr, {k.split('_')[-1]: d[k] for k in keys if 'coursesimsoc' in k})
EOF
