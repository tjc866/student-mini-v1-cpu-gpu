#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 .agent/pick_dump_ids.py | head -15
IDX=$(awk '{print $1}' /tmp/dumpnames.txt | paste -sd, -)
cd "$ROOT/gate" || exit 1
rm -rf out-soc20k-orig && mkdir -p out-soc20k-orig
GS_DUMP_CYCLE=4162 GS_DUMP_NETS="$IDX" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig/program.txt" \
  "$ROOT/gate/work/program-soc-orig/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-soc20k-orig 2>&1 | grep -a 'DUMP 4162' | head -1 > /tmp/dump4162.txt
python3 - <<'EOF'
names = {}
for line in open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/work/program-soc-orig/names.txt'):
    p = line.split(None, 1)
    if len(p) == 2 and p[0].isdigit():
        names[p[0]] = p[1].strip()
line = open('/tmp/dump4162.txt').read()
toks = line.split()[2:]
by = {}
for t in toks:
    if '=' not in t: continue
    i, v = t.split('=')
    by[names.get(i, i)] = v
for k in sorted(by):
    print(k, '=', by[k])
EOF
