#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-short0; rm -f out-short0/*
./work/gatesim3 work/program-vortex/program.txt work/program-vortex/saifmap.txt \
  "$ROOT/.agent/vortex_trace0_short.txt" out-short0 --check-from 0 --mismatch-log 20 > "$ROOT/.agent/gatesim_short0.log" 2>&1
echo "rc=$?"
cat "$ROOT/.agent/gatesim_short0.log" | tail -2
cat out-short0/mismatch.log 2>/dev/null | head -5
python3 -c "import json;d=json.load(open('out-short0/gatesim.json'));print({k:d[k] for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle')});print(d['first_mismatch_bits'][:100])"
