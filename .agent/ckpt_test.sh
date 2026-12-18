#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
pkill -f 'gatesim2.*soc_trace_20k' 2>/dev/null
sleep 1
rm -rf out-ck && mkdir -p out-ck
./work/gatesim2 work/program-soc-pnr/program.txt work/program-soc-pnr/saifmap.txt soc/soc_trace_20k.txt out-ck \
  --mismatch-log 5 --ckpt out-ck/ckpt.bin --ckpt-every 3000 > out-ck/log1 2>&1 &
PID=$!
sleep 5
kill -9 "$PID" 2>/dev/null
sleep 1
echo "--- log1 (killed) ---"; tail -2 out-ck/log1
ls -la out-ck/
echo "--- resume ---"
./work/gatesim2 work/program-soc-pnr/program.txt work/program-soc-pnr/saifmap.txt soc/soc_trace_20k.txt out-ck \
  --mismatch-log 5 --ckpt out-ck/ckpt.bin --ckpt-every 3000 > out-ck/log2 2>&1
echo "resume_rc=$?"
grep -E 'RESUME|CKPT' out-ck/log2 | head -2
tail -1 out-ck/log2
ec=$?
echo "--- json ---"
head -c 260 out-ck/gatesim.json; echo
