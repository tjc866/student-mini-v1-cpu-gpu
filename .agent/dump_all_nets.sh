#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
g++ -O3 -std=c++17 -o gate/work/gatesim3 sources/tools/gatesim/gatesim.cpp || exit 1
python3 - <<'PY'
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
for tag, src in (('pre','gate/logs/vortex-nano-trace0.txt'),):
    pass
out=open(ROOT+'.agent/vortex_trace0_204.txt','w')
for l in open(ROOT+'gate/logs/vortex-nano-trace0.txt'):
    if l.startswith('L'): out.write(l); continue
    if l.startswith('E'): break
    t=l.split()
    if int(t[1])>204: break
    out.write(l)
out.write('E 205\n'); out.close()
print('trace204 ok')
PY
cd "$ROOT/gate" || exit 1
mkdir -p out-all-r out-all-p
for tag in routed pre; do
  if [ "$tag" = "routed" ]; then prog=work/program-vortex; else prog=work/program-vortex-pre; fi
  rm -f out-all-$tag/*
  GS_DUMP_FROM=204 GS_DUMP_TO=204 GS_DUMP_NETS=ALL \
    ./work/gatesim3 $prog/program.txt $prog/saifmap.txt \
    "$ROOT/.agent/vortex_trace0_204.txt" out-all-$tag --check-from 1000 \
    > "$ROOT/gate/logs/vortex-dumpall-$tag.log" 2>&1
  echo "$tag rc=$? dumpbytes=$(wc -c < $ROOT/gate/logs/vortex-dumpall-$tag.log)"
done
