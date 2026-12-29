#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'PY'
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
src=ROOT+'gate/logs/vortex-nano-porttrace-syn.txt'
dst=ROOT+'gate/logs/vortex-nano-trace-syn.txt'
last=0;n=0
with open(src) as f, open(dst,'w') as g:
    for l in f:
        if l.startswith('L') or not l.strip():
            g.write(l); continue
        t=l.split()
        if t[0]=='E': continue
        last=max(last,int(t[1])); g.write(l); n+=1
    g.write('E %d\n'%(last+1))
print('events',n,'last',last,'E',last+1)
PY
cd "$ROOT/gate" || exit 1
for tag in pre routed; do
  if [ "$tag" = "pre" ]; then prog=work/program-vortex-pre; else prog=work/program-vortex; fi
  mkdir -p out-syn-$tag; rm -f out-syn-$tag/*
  ./work/gatesim3 $prog/program.txt $prog/saifmap.txt \
    "$ROOT/gate/logs/vortex-nano-trace-syn.txt" out-syn-$tag --mismatch-log 20 \
    --qualify "$ROOT/.agent/vortex_qualify.txt" > "$ROOT/gate/logs/gatesim-syn-$tag.log" 2>&1
  echo "== $tag rc=$?"
  head -3 out-syn-$tag/mismatch.log 2>/dev/null
  python3 - "$tag" <<'PY'
import json, sys
tag = sys.argv[1]
d = json.load(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/out-syn-%s/gatesim.json' % tag))
print({k: d[k] for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle','races','nets','elements','flops','macros')})
print('first bits:', d['first_mismatch_bits'][:140])
PY
done
