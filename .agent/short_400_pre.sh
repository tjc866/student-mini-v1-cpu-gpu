#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-short400-pre; rm -f out-short400-pre/*
./work/gatesim3 work/program-vortex-pre/program.txt work/program-vortex-pre/saifmap.txt \
  "$ROOT/.agent/vortex_trace0_400.txt" out-short400-pre --check-from 0 --mismatch-log 20 \
  --qualify "$ROOT/.agent/vortex_qualify.txt" > "$ROOT/.agent/gatesim_short400_pre.log" 2>&1
echo "rc=$?"
tail -1 "$ROOT/.agent/gatesim_short400_pre.log"
head -3 out-short400-pre/mismatch.log 2>/dev/null
python3 -c "import json;d=json.load(open('out-short400-pre/gatesim.json'));print({k:d[k] for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle')});print(d['first_mismatch_bits'][:120])"
