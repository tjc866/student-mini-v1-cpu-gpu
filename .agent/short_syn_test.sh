#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'PY'
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
out=open(ROOT+'.agent/vortex_trace_syn_c3000.txt','w')
last=0
for l in open(ROOT+'gate/logs/vortex-nano-trace-syn.txt'):
    if l.startswith('L'): out.write(l); continue
    if l.startswith('E'): break
    t=l.split()
    if int(t[1])>3000: break
    out.write(l); last=max(last,int(t[1]))
out.write('E %d\n'%(last+1)); out.close()
print('cut at', last+1)
PY
cd "$ROOT/gate" || exit 1
mkdir -p out-syn-short; rm -f out-syn-short/*
time timeout 600 ./work/gatesim3 work/program-vortex-pre/program.txt work/program-vortex-pre/saifmap.txt \
  "$ROOT/.agent/vortex_trace_syn_c3000.txt" out-syn-short --mismatch-log 20 \
  --qualify "$ROOT/.agent/vortex_qualify.txt" > "$ROOT/.agent/gatesim_syn_short.log" 2>&1
echo "rc=$?"
tail -3 "$ROOT/.agent/gatesim_syn_short.log"
head -3 out-syn-short/mismatch.log 2>/dev/null
