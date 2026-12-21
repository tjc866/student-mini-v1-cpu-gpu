#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 .agent/make_vortex_qualify.py
python3 - <<'PY'
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
out=open(ROOT+'.agent/vortex_trace0_400.txt','w')
for l in open(ROOT+'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L'):
        out.write(l); continue
    if l.startswith('E'):
        break
    t=l.split()
    if int(t[1])>400: break
    out.write(l)
out.write('E 401\n'); out.close()
print('ok')
PY
cd "$ROOT/gate" || exit 1
mkdir -p out-short400; rm -f out-short400/*
./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  "$ROOT/.agent/vortex_trace0_400.txt" out-short400 --check-from 0 --mismatch-log 20 \
  --qualify "$ROOT/.agent/vortex_qualify.txt" > "$ROOT/.agent/gatesim_short400.log" 2>&1
echo "rc=$?"
tail -1 "$ROOT/.agent/gatesim_short400.log"
head -3 out-short400/mismatch.log 2>/dev/null
python3 -c "import json;d=json.load(open('out-short400/gatesim.json'));print({k:d[k] for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle')});print(d['first_mismatch_bits'][:120])"
