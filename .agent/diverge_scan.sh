#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 - <<'PY'
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
import sys
cycles = [5, 10, 20, 40, 80, 120, 160, 190, 200, 204]
for c in cycles:
    out = open(ROOT + '.agent/vortex_trace0_c%d.txt' % c, 'w')
    for l in open(ROOT + 'gate/logs/vortex-nano-trace0.txt'):
        if l.startswith('L'):
            out.write(l); continue
        if l.startswith('E'):
            break
        t = l.split()
        if int(t[1]) > c:
            break
        out.write(l)
    out.write('E %d\n' % (c + 1))
    out.close()
print('traces written')
PY
cd "$ROOT/gate" || exit 1
for c in 5 10 20 40 80 120 160 190 200 204; do
  for tag in routed pre; do
    if [ "$tag" = "routed" ]; then prog=work/program-vortex; else prog=work/program-vortex-pre; fi
    mkdir -p out-all-$tag; rm -f out-all-$tag/*
    GS_DUMP_FROM=$c GS_DUMP_TO=$c GS_DUMP_NETS=ALL \
      ./work/gatesim3 $prog/program.txt $prog/saifmap.txt \
      "$ROOT/.agent/vortex_trace0_c${c}.txt" out-all-$tag --check-from 1000000 \
      > "$ROOT/gate/logs/dump-$tag-c$c.log" 2>&1
  done
  python3 - "$c" <<'PY'
import re, sys
c = sys.argv[1]
ROOT='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
def names(p):
    d = {}
    for l in open(p):
        t = l.rstrip('\n').split(' ', 1); d[int(t[0])] = t[1]
    return d
def dump(p):
    for l in open(p):
        if l.startswith('DUMP %s ' % c):
            return dict((int(a), int(b)) for a, b in re.findall(r'(\d+)=(\d)', l))
    return {}
nr = names(ROOT+'gate/work/program-vortex/names.txt')
np_ = names(ROOT+'gate/work/program-vortex-pre/names.txt')
dr = dump(ROOT+'gate/logs/dump-routed-c%s.log' % c)
dp = dump(ROOT+'gate/logs/dump-pre-c%s.log' % c)
vr = {nr[k]: v for k, v in dr.items() if k in nr}
vp = {np_[k]: v for k, v in dp.items() if k in np_}
common = set(vr) & set(vp)
diff = [n for n in common if vr[n] != vp[n]]
real = [n for n in diff if not n.startswith('$gatesim$') and 'ram[' not in n and 'iq' not in n]
print('cycle %s common %d differing %d real %d' % (c, len(common), len(diff), len(real)))
for n in real[:6]:
    print('    D %-80s r=%d p=%d' % (n[-80:], vr[n], vp[n]))
PY
done
